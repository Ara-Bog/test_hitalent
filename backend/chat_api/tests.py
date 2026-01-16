from django.urls import reverse
from rest_framework.test import APITestCase
from rest_framework import status
from .models import Chat, Message

class ChatAPITestCase(APITestCase):
    def setUp(self) -> None:
        super().setUp()
        self.client.default_format = 'json' 
        self.chat = Chat.objects.create(title='Test Chat')
        self.init_chat_count = Chat.objects.count()
        self.init_messages_count = Message.objects.count()

    # chat tests
    def test_create_chat(self) -> None:
        url = reverse('create_chat')
        data = {'title': 'New Chat'}
        response = self.client.post(url, data)
        
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Chat.objects.count(), self.init_chat_count + 1)

    def test_create_chat_bad_title(self) -> None:
        url = reverse('create_chat')
        test_cases = [{'title': ''}, {}, {'title': 'a'*201}]
        
        for data in test_cases:
            response = self.client.post(url, data)
            
            self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
            self.assertEqual(Chat.objects.count(), self.init_chat_count)

    # messages test 
    def test_create_message_success(self) -> None:
        url = reverse('create_message', args=[self.chat.pk])
        data = {'text': 'test'}
        
        response = self.client.post(url, data)
        
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Message.objects.filter(chat=self.chat).count(), 1)
        self.assertEqual(response.data['text'], 'test')
        self.assertEqual(response.data['chat'], self.chat.pk)

    def test_create_multiple_messages(self) -> None:
        url = reverse('create_message', args=[self.chat.pk])
        data = {'text': 'test'}
        
        response1 = self.client.post(url, data)
        self.assertEqual(response1.status_code, status.HTTP_201_CREATED)
        
        response2 = self.client.post(url, data)
        self.assertEqual(response2.status_code, status.HTTP_201_CREATED)
        
        self.assertEqual(Message.objects.filter(chat=self.chat).count(), 2)

    def test_create_message_bad_text(self) -> None:
        url = reverse('create_message', args=[self.chat.pk])
        data_array = [{'text': ''}, {}, {'title': 'a'*5001}]
        
        for data in data_array:
            response = self.client.post(url, data)
            
            self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
            self.assertEqual(Message.objects.count(), self.init_messages_count)

    def test_create_message_bad_chat(self) -> None:
        url = reverse('create_message', args=[self.chat.pk+1])
        data = {'text': 'Test'}
        
        response = self.client.post(url, data)
            
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)
        self.assertEqual(Message.objects.count(), self.init_messages_count)
    
    # chat get messages
    def test_get_chat_without_messages(self) -> None:
        url = reverse('chat_details', args=[self.chat.pk])
        response = self.client.get(url)
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data['messages']), 0)

    def test_get_chat_with_messages(self) -> None:
        text_msg = 'Test'
        amount_msgs = 10
        limit_msgs = 2
        for i in range(1, amount_msgs + 1):
            Message.objects.create(chat=self.chat, text=f'{text_msg}{i}')

        url = reverse('chat_details', args=[self.chat.pk])
        response = self.client.get(url, {'limit': limit_msgs})
        data = response.data
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(Message.objects.count(), self.init_messages_count + amount_msgs)
        self.assertEqual(len(data['messages']), limit_msgs)
        for i, chat_message in enumerate(data['messages']):
            correct_i = amount_msgs - limit_msgs + i + 1
            self.assertEqual(chat_message['text'], f'{text_msg}{correct_i}')

    def test_delete_chat(self) -> None:
        chat_id = self.chat.pk
        
        url = reverse('chat_details', args=[chat_id])
        response = self.client.delete(url)

        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertFalse(Chat.objects.filter(pk=chat_id).exists())
        
        get_response = self.client.get(url)
        self.assertEqual(get_response.status_code, status.HTTP_404_NOT_FOUND)

    def test_delete_chat_cascades_to_messages(self) -> None:
        message1 = Message.objects.create(chat=self.chat, text="Test")
        message2 = Message.objects.create(chat=self.chat, text="Test")
        
        url = reverse('chat_details', args=[self.chat.pk])
        response = self.client.delete(url)
        
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        
        self.assertFalse(Chat.objects.filter(pk=self.chat.pk).exists())
        
        self.assertEqual(Message.objects.count(), self.init_messages_count)
        
        self.assertFalse(Message.objects.filter(pk=message1.pk).exists())
        self.assertFalse(Message.objects.filter(pk=message2.pk).exists())