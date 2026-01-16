from rest_framework.views import APIView
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework.request import Request
from rest_framework import status
from django.shortcuts import get_object_or_404
from .serializers import *
from .models import *
import logging

logger = logging.getLogger(__name__)

@api_view(['POST'])
def create_chat(request: Request) -> Response:
    logger.info(f"Создание чата с данными: {request.data}")
    serializer = ChatSerializer(data=request.data)

    if serializer.is_valid():
        serializer.save()
        logger.info(f"Чат успешно создан: {serializer.data}")
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    
    logger.info(f"Ошибка создания чата: {serializer.errors}")
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['POST'])
def create_message(request: Request, chat_id: int) -> Response:
    """Создание сообщения в чате"""
    logger.info(f"Создание сообщения в чате: {request.data}")
    get_object_or_404(Chat, id=chat_id)
    
    serializer = MessageSerializer(data={
        **request.data,
        'chat': chat_id
    })
    
    if serializer.is_valid():
        serializer.save()
        logger.info(f"Сообщение создано: {serializer.data}")
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    
    logger.info(f"Ошибка создания сообщения: {serializer.errors}")
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class ChatDetailView(APIView):
    def get(self, request: Request, chat_id: int) -> Response:
        """Получить информацию о чате и последние N сообщений"""
        logger.info(f"Получение информации чата и сообщений")
        try:
            query_limit = int(request.query_params.get('limit', 20))
            limit = min(query_limit, 100)
        except ValueError:
            logger.info(f"Ошибка обработки лимита: {request.query_params.get('limit')}")
            limit = 20
        chat = get_object_or_404(Chat, id=chat_id)
        
        chat_data = ChatSerializer(chat).data

        last_messages_ids = Message.objects.filter(chat_id=chat_id).order_by('-created_at')[:limit].values('id')
        messages = Message.objects.filter(id__in=last_messages_ids).order_by('created_at')
        messages_data = MessageSerializer(messages, many=True).data
        logger.info(f"Отдано сообщений: {len(messages_data)}\nДля чата: {chat_data}")
        return Response({
            'chat': chat_data,
            'messages': messages_data 
        }, status=status.HTTP_200_OK)
    
    def delete(self, request: Request, chat_id: int) -> Response:
        """Удалить чат"""
        chat = get_object_or_404(Chat, id=chat_id)
        
        chat.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)