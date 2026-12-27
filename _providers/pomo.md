---
access_model:
  confidence: high
  label: Paid self-serve subscription with a 7-day trial; API access requires an account
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - https://api.usepomo.ai/api/payment/subscription/plans
  - https://usepomo.ai/llms.txt
  trial: true
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://api.usepomo.ai
  baseurl_source: declared
  description: The ab-groups API from Pomo — 6 operation(s) for ab-groups.
  name: Pomo Ab Groups API
  phrasing_intents:
  - id: list_ab_groups_api_ab_groups_get
    intent: List ad groups
    question: Which ad groups do I have?
  - id: create_ab_group_api_ab_groups_post
    intent: Create an ad group
    question: How do I group ads together for A/B testing?
  - id: get_ab_group_api_ab_groups__ab_group_id__get
    intent: Get an ad group
    question: What are the settings of one ad group?
  - id: update_ab_group_api_ab_groups__ab_group_id__patch
    intent: Update an ad group
    question: Can I pause or end an ad group?
  - id: delete_ab_group_api_ab_groups__ab_group_id__delete
    intent: Delete an ad group
    question: How do I delete an ad group?
  - id: get_ab_group_metrics_api_ab_groups__ab_group_id__metrics_get
    intent: Get an ad group's metrics
    question: How is an ad group performing?
  - id: add_members_api_ab_groups__ab_group_id__members_post
    intent: Add ads to an ad group
    question: How do I add more ads to an existing ad group?
  - id: remove_member_api_ab_groups__ab_group_id__members__ad_id__delete
    intent: Remove an ad from an ad group
    question: How do I take one ad out of an ad group?
  phrasing_ops: 9
  slug: pomo-ab-groups-api
- baseURL: https://api.usepomo.ai
  baseurl_source: declared
  description: The agent-jobs API from Pomo — 5 operation(s) for agent-jobs.
  name: Pomo Agent Jobs API
  phrasing_intents:
  - id: start_async_job_api_chat_agentic_async_post
    intent: Start an async agentic job
    question: How do I kick off a long-running agentic job without waiting?
  - id: stream_job_progress_api_chat_agentic_jobs__job_id__stream_get
    intent: Stream progress of an agentic job
    question: Can I get real-time progress updates for an agentic job?
  - id: get_job_status_api_chat_agentic_jobs__job_id__get
    intent: Poll an agentic job's status
    question: Is my agentic job still running or has it failed?
  - id: cancel_job_api_chat_agentic_jobs__job_id__cancel_post
    intent: Cancel an agentic job
    question: Can I stop an agentic job that is still running?
  - id: list_jobs_api_chat_agentic_jobs_get
    intent: List agentic jobs
    question: Which agentic jobs have I run recently?
  phrasing_ops: 5
  slug: pomo-agent-jobs-api
- baseURL: https://api.usepomo.ai
  baseurl_source: declared
  description: The agentic-chat API from Pomo — 3 operation(s) for agentic-chat.
  name: Pomo Agentic Chat API
  phrasing_intents:
  - id: chat_api_agentic_chat_post
    intent: Send a chat message to an agent
    question: How do I send a message to an agent and keep the conversation going?
  - id: chat_job_api_agentic_chat_job_post
    intent: Start an async chat job
    question: Can I start a chat turn as an asynchronous job and poll it later?
  - id: mention_targets_api_agentic_chat_mention_targets_get
    intent: List teams and active agents for @mentions
    question: Which teams and agents can I @mention in a chat?
  phrasing_ops: 3
  slug: pomo-agentic-chat-api
- baseURL: https://api.usepomo.ai
  baseurl_source: declared
  description: The agentic-conversations API from Pomo — 7 operation(s) for agentic-conversations.
  name: Pomo Agentic Conversations API
  phrasing_intents:
  - id: create_conversation_api_agentic_conversations_post
    intent: Start a new agent conversation
    question: How do I start a new agent conversation for a company profile?
  - id: list_conversations_api_agentic_conversations_get
    intent: List active agent conversations
    question: Which agent conversations have I been working on?
  - id: upload_attachments_api_agentic_conversations__conversation_id__attachments_post
    intent: Upload files to a conversation
    question: How do I attach files to an agent conversation?
  - id: get_conversation_inbox_summary_api_agentic_conversations_inbox_summary_get
    intent: Get unread conversation counts
    question: How many unread agent conversations do I have?
  - id: get_conversation_api_agentic_conversations__conversation_id__get
    intent: Get an agent conversation
    question: What messages are in a specific agent conversation?
  - id: update_conversation_api_agentic_conversations__conversation_id__patch
    intent: Rename or update a conversation
    question: Can I rename an agent conversation?
  - id: delete_conversation_api_agentic_conversations__conversation_id__delete
    intent: Delete an agent conversation
    question: How do I delete an agent conversation I no longer need?
  - id: update_message_feedback_api_agentic_conversations__conversation_id__messages__message_id__feedback_patch
    intent: Rate an assistant message
    question: How do I upvote or downvote an assistant message?
  phrasing_ops: 10
  slug: pomo-agentic-conversations-api
- baseURL: https://api.usepomo.ai
  baseurl_source: declared
  description: The agentic-tasks API from Pomo — 5 operation(s) for agentic-tasks.
  name: Pomo Agentic Tasks API
  phrasing_intents:
  - id: capability_check_api_agentic_tasks_capability_check_post
    intent: Check agentic task capability
    question: Can my agent run agentic tasks?
  - id: create_agent_task_api_agentic_tasks_post
    intent: Create an agent task
    question: How do I create an agent task to research a company profile?
  - id: list_agent_tasks_api_agentic_tasks_get
    intent: List agent tasks
    question: What agent tasks are running for a company profile?
  - id: patch_agent_task_api_agentic_tasks__task_id__patch
    intent: Update an agent task
    question: How do I pause or resume an agent task?
  - id: delete_agent_task_api_agentic_tasks__task_id__delete
    intent: Delete an agent task
    question: How do I delete an agent task?
  - id: run_task_now_api_agentic_tasks__task_id__run_now_post
    intent: Run an agent task now
    question: How do I trigger an agent task immediately?
  - id: list_task_runs_api_agentic_tasks__task_id__runs_get
    intent: List the runs of an agentic task
    question: How do I see the history of every run of an agentic task?
  phrasing_ops: 7
  slug: pomo-agentic-tasks-api
- baseURL: https://api.usepomo.ai
  baseurl_source: declared
  description: The agentic-teams API from Pomo — 49 operation(s) for agentic-teams.
  name: Pomo Agentic Teams API
  phrasing_intents:
  - id: create_team_api_agentic_teams_post
    intent: Create an agentic team
    question: How do I create a new agentic team?
  - id: list_teams_api_agentic_teams_get
    intent: List agentic teams
    question: Which agentic teams exist in my organization?
  - id: list_team_templates_api_agentic_teams_templates_get
    intent: List agentic team templates
    question: What team templates are available to build agentic teams?
  - id: get_team_policy_api_agentic_teams_policy_get
    intent: Get an agentic team's policy
    question: What policy governs the agentic teams in my organization?
  - id: get_active_team_api_agentic_teams_active_get
    intent: Get my active agentic team
    question: Which agentic team is my active team right now?
  - id: get_team_fleet_snapshot_api_agentic_teams_fleet_get
    intent: Get the agentic team fleet snapshot
    question: How many agentic teams are running across my organization?
  - id: get_team_workspace_init_api_agentic_teams_workspace_init_get
    intent: Get an agentic team's workspace init
    question: What does a new agentic team's workspace look like?
  - id: update_team_agent_api_agentic_teams__team_id__agents__agent_id__patch
    intent: Update an agentic team agent
    question: How do I rename or disable an agent in my agentic team?
  phrasing_ops: 54
  slug: pomo-agentic-teams-api
- baseURL: https://api.usepomo.ai
  baseurl_source: declared
  description: The agentic-user API from Pomo — 1 operation(s) for agentic-user.
  name: Pomo Agentic User API
  phrasing_intents:
  - id: stream_user_conversation_events_api_agentic_user_conversation_stream_get
    intent: Stream a user's conversation events
    question: How do I get new messages from all of a user's conversations in real time?
  phrasing_ops: 1
  slug: pomo-agentic-user-api
- baseURL: https://api.usepomo.ai
  baseurl_source: declared
  description: The ai-campaign API from Pomo — 2 operation(s) for ai-campaign.
  name: Pomo AI Campaign API
  phrasing_intents:
  - id: start_ai_campaign_from_intelligence_job_api_ai_campaign_from_intelligence_job_post
    intent: Start an AI campaign from an intelligence card
    question: How do I launch an AI campaign from a normalized intelligence card?
  - id: suggest_ai_campaign_offering_from_intelligence_api_ai_campaign_from_intelligence_offering_suggestion_post
    intent: Suggest a product offering from intelligence
    question: What product offering should I target before generating a full AI campaign?
  phrasing_ops: 2
  slug: pomo-ai-campaign-api
- baseURL: https://api.usepomo.ai
  baseurl_source: declared
  description: The ai-personas API from Pomo — 5 operation(s) for ai-personas.
  name: Pomo AI Personas API
  phrasing_intents:
  - id: get_personas_api_ai_personas_personas_get
    intent: List AI personas
    question: Which AI personas exist for my company?
  - id: get_persona_groups_api_ai_personas_personas_groups_get
    intent: List persona target groups
    question: What target audience groups exist for personas?
  - id: generate_personas_api_ai_personas_personas_generate_post
    intent: Generate AI personas
    question: How do I generate AI personas for my company?
  - id: delete_persona_api_ai_personas_personas__persona_id__delete
    intent: Delete an AI persona
    question: How do I deactivate one AI persona?
  - id: bulk_delete_personas_api_ai_personas_personas_bulk_delete_post
    intent: Delete many AI personas at once
    question: Can I remove several AI personas in one request?
  phrasing_ops: 5
  slug: pomo-ai-personas-api
- baseURL: https://api.usepomo.ai
  baseurl_source: declared
  description: The ai-policy API from Pomo — 9 operation(s) for ai-policy.
  name: Pomo AI Policy API
  phrasing_intents:
  - id: get_ai_policy_state_api_ai_policy_get
    intent: Get the AI policy state
    question: Is the AI policy currently active for my organization?
  - id: update_ai_policy_settings_api_ai_policy_settings_put
    intent: Enable or disable the AI policy
    question: How do I turn the AI policy on or off for a purpose?
  - id: generate_ai_policy_draft_api_ai_policy_generate_post
    intent: Generate a draft of the AI policy
    question: Can I get a draft of the AI policy generated automatically?
  - id: update_ai_policy_draft_api_ai_policy_draft_put
    intent: Edit the AI policy draft
    question: How do I revise the text of the AI policy draft?
  - id: save_ai_policy_api_ai_policy_save_post
    intent: Save the AI policy
    question: How do I save the AI policy so it can be activated?
  - id: generate_ai_policy_version_name_api_ai_policy_generate_version_name_post
    intent: Generate a short version name for the policy
    question: Can I get a short version name for my AI policy?
  - id: activate_ai_policy_api_ai_policy_activate_post
    intent: Activate an AI policy version
    question: How do I activate a specific AI policy version?
  - id: list_ai_policy_violations_api_ai_policy_violations_get
    intent: List AI policy violations
    question: Which AI policy violations have been detected?
  phrasing_ops: 9
  slug: pomo-ai-policy-api
- baseURL: https://api.usepomo.ai
  baseurl_source: declared
  description: The ai-product-lab API from Pomo — 9 operation(s) for ai-product-lab.
  name: Pomo AI Product Lab API
  phrasing_intents:
  - id: brainstorm_product_ideas_api_ai_product_lab_product_brainstorm_brainstorm_post
    intent: Brainstorm product ideas from a prompt
    question: How do I generate new product ideas from a company profile or offering?
  - id: get_brainstorm_sessions_api_ai_product_lab_product_brainstorm_sessions_get
    intent: List brainstorming sessions
    question: What brainstorming sessions have I run for this company?
  - id: get_brainstorm_session_api_ai_product_lab_product_brainstorm_sessions__session_id__get
    intent: Get one brainstorm session
    question: What ideas came out of a specific brainstorm session?
  - id: delete_brainstorm_session_api_ai_product_lab_product_brainstorm_sessions__session_id__delete
    intent: Delete a brainstorm session
    question: Can I delete a brainstorm session I no longer need?
  - id: get_sessions_by_offering_api_ai_product_lab_product_brainstorm_sessions_by_offering__offering_id__get
    intent: List brainstorm sessions for an offering
    question: Which brainstorm sessions were run for a particular product offering?
  - id: test_product_launch_api_ai_product_lab_product_brainstorm_test_post
    intent: Start testing a product idea with personas
    question: How do I test a product idea with AI personas?
  - id: get_test_results_api_ai_product_lab_product_brainstorm_test__test_id__get
    intent: Get a product test's overall results
    question: What were the overall results of a product launch test?
  - id: get_test_persona_responses_api_ai_product_lab_product_brainstorm_test__test_id__responses_get
    intent: Get persona responses to a product test
    question: What did the AI personas say about a product idea in a test?
  phrasing_ops: 10
  slug: pomo-ai-product-lab-api
- baseURL: https://api.usepomo.ai
  baseurl_source: declared
  description: The ai-testing API from Pomo — 15 operation(s) for ai-testing.
  name: Pomo AI Testing API
  slug: pomo-ai-testing-api
- baseURL: https://api.usepomo.ai
  baseurl_source: declared
  description: The analytics API from Pomo — 2 operation(s) for analytics.
  name: Pomo Analytics API
  phrasing_intents:
  - id: get_genai_usage_stats_api_users_analytics_genai_usage_get
    intent: Get my GenAI usage counts
    question: How many text and image generations have I used?
  - id: get_genai_usage_with_quota_api_users_analytics_genai_usage_with_quota_get
    intent: Get GenAI usage with quota labels
    question: How close am I to my GenAI quota?
  phrasing_ops: 2
  slug: pomo-analytics-api
- baseURL: https://api.usepomo.ai
  baseurl_source: declared
  description: The auth API from Pomo — 12 operation(s) for auth.
  name: Pomo Auth API
  phrasing_intents:
  - id: check_registration_status_api_auth_status_get
    intent: Check whether I am registered
    question: Am I registered and authenticated with Pomo?
  - id: touch_registration_lead_api_auth_registration_touch_post
    intent: Record a registration lead before ToS
    question: Can I capture a signed-in identity before the user submits ToS or account details?
  - id: register_init_api_auth_register_init_post
    intent: Initialize registration after ToS
    question: How do I create a user and organization after the user accepts the ToS?
  - id: register_finalize_api_auth_register_finalize_post
    intent: Finalize registration with plan and payment
    question: How do I finish registration after the user picks a plan and pays?
  - id: get_invitation_info_from_query_api_auth_invitation_get
    intent: Preview an invitation from a query token
    question: Can I preview an organization invitation using a query parameter token?
  - id: get_invitation_info_api_auth_invitation__invite_token__get
    intent: Preview an organization invitation
    question: Can I preview an organization invitation before accepting it?
  - id: accept_invitation_api_auth_accept_invitation_post
    intent: Accept an organization invitation
    question: How do I accept an organization invitation as a new user?
  - id: register_user_api_auth_register_post
    intent: Register a new user creating their own org
    question: How do I register a new user who wants to create their own organization?
  phrasing_ops: 12
  slug: pomo-auth-api
- baseURL: https://api.usepomo.ai
  baseurl_source: declared
  description: The brand-workflow API from Pomo — 29 operation(s) for brand-workflow.
  name: Pomo Brand Workflow API
  phrasing_intents:
  - id: preflight_company_url_api_workflow_brand_generation_step1_preflight_url_post
    intent: Preflight a company URL for brand generation
    question: How do I check a company website before starting brand generation?
  - id: get_workflow_status_api_workflow_brand_generation_status_get
    intent: Check brand generation workflow status
    question: Has the brand generation workflow for a company finished?
  - id: upload_analysis_files_api_workflow_brand_generation_step1_upload_files_post
    intent: Upload files for brand generation step 1
    question: How do I upload analysis files for brand generation?
  - id: get_workflow_files_api_workflow_brand_generation_step1_files_get
    intent: List files for brand generation step 1
    question: Which files are attached to a brand generation workflow?
  - id: extract_company_info_api_workflow_brand_generation_step1_extract_post
    intent: Extract company info from a URL
    question: How do I pull a company's name, industry and location from its website?
  - id: confirm_company_info_api_workflow_brand_generation_step1_confirm_post
    intent: Confirm extracted company info
    question: How do I confirm the company information before moving to step 2?
  - id: discover_product_offerings_api_workflow_brand_generation_step2_discover_post
    intent: Discover a company's product offerings
    question: How do I find the products a company sells from its website?
  - id: confirm_product_lines_api_workflow_brand_generation_step2_confirm_post
    intent: Confirm product lines and SKUs
    question: How do I confirm the SKUs a company sells?
  phrasing_ops: 29
  slug: pomo-brand-workflow-api
- baseURL: https://api.usepomo.ai
  baseurl_source: declared
  description: The brand-workflow-sse API from Pomo — 5 operation(s) for brand-workflow-sse.
  name: Pomo Brand Workflow Sse API
  phrasing_intents:
  - id: stream_brand_workflow_events_api_brand_workflow_sse_stream__process_id__get
    intent: Stream events for one brand workflow
    question: How do I get real-time events for a single brand workflow process?
  - id: stream_all_workflow_events_api_brand_workflow_sse_stream_get
    intent: Stream all brand workflow events
    question: Can I get every brand workflow event for my user in one stream?
  - id: test_workflow_events_api_brand_workflow_sse_test__process_id__post
    intent: Send test events to a brand workflow
    question: How do I emit sample brand workflow events for testing?
  - id: get_workflow_state_api_brand_workflow_sse_state__process_id__get
    intent: Get the live state of a brand workflow
    question: What is the latest live state of a brand workflow process?
  - id: get_active_workflow_api_brand_workflow_sse_active_get
    intent: Get my active brand workflow
    question: Which brand workflow process is active for my company and URL?
  phrasing_ops: 5
  slug: pomo-brand-workflow-sse-api
- baseURL: https://api.usepomo.ai
  baseurl_source: declared
  description: The Budget Estimate API from Pomo — 1 operation(s) for budget estimate.
  name: Pomo Budget Estimate API
  phrasing_intents:
  - id: budget_estimate_api_campaigns_budget_estimate_post
    intent: Estimate a campaign's ad spend budget
    question: How much will a campaign cost to run in a given country?
  phrasing_ops: 1
  slug: pomo-budget-estimate-api
- baseURL: https://api.usepomo.ai
  baseurl_source: declared
  description: The campaign-analytics API from Pomo — 4 operation(s) for campaign-analytics.
  name: Pomo Campaign Analytics API
  phrasing_intents:
  - id: get_dashboard_summary_api_campaign_analytics_dashboard_summary_get
    intent: Get campaign analytics summary for the dashboard
    question: What are the aggregated campaign metrics for the dashboard?
  - id: get_campaign_analytics_api_campaign_analytics_campaigns__campaign_id__get
    intent: Get analytics for one campaign
    question: How is a specific campaign performing?
  - id: refresh_campaign_analytics_api_campaign_analytics_refresh_post
    intent: Refresh campaign analytics from platforms
    question: How do I pull the latest analytics from Google, Meta and Amazon?
  - id: setup_platform_integration_api_campaign_analytics_platform_integration_post
    intent: Set up a platform analytics integration
    question: How do I connect my Google Ads account for analytics?
  phrasing_ops: 4
  slug: pomo-campaign-analytics-api
- baseURL: https://api.usepomo.ai
  baseurl_source: declared
  description: The Campaign Geo API from Pomo — 2 operation(s) for campaign geo.
  name: Pomo Campaign Geo API
  phrasing_intents:
  - id: reverse_geocode_campaign_pin_api_campaigns_geo_reverse_geocode_get
    intent: Resolve a map pin to postal and city
    question: What city and postal code is a pin on the map at?
  - id: resolve_campaign_postal_code_api_campaigns_geo_postal_code_get
    intent: Resolve a typed postal code
    question: What city and region does a typed postal code resolve to?
  phrasing_ops: 2
  slug: pomo-campaign-geo-api
- baseURL: https://api.usepomo.ai
  baseurl_source: declared
  description: The campaign-ideas API from Pomo — 2 operation(s) for campaign-ideas.
  name: Pomo Campaign Ideas API
  phrasing_intents:
  - id: generate_simple_campaigns_api_campaign_ideas__company_profile_id__simple_post
    intent: Start simple campaign generation
    question: How do I kick off simple campaign generation for a company profile?
  - id: save_campaigns_api_campaign_ideas__company_profile_id__save_post
    intent: Save edited campaign ideas
    question: How do I save my edits to generated campaign ideas?
  phrasing_ops: 2
  slug: pomo-campaign-ideas-api
- baseURL: https://api.usepomo.ai
  baseurl_source: declared
  description: The Campaign Images API from Pomo — 5 operation(s) for campaign images.
  name: Pomo Campaign Images API
  phrasing_intents:
  - id: start_campaign_image_edit_job_api_campaigns_images_edit_image_job_post
    intent: Generate edited image variations for a campaign
    question: How do I generate new edited versions of a campaign image?
  - id: select_campaign_image_api_campaigns_images_select_image_post
    intent: Select an edited image variation for a campaign
    question: How do I pick one of the generated image variations for a campaign?
  - id: select_campaign_video_api_campaigns_images_select_video_post
    intent: Replace a campaign's ad video
    question: How do I swap in a different video for an ad campaign?
  - id: batch_select_campaign_images_api_campaigns_images_batch_select_images_post
    intent: Select images for many campaigns at once
    question: Can I update the selected images across several campaigns in one request?
  - id: get_campaign_image_history_api_campaigns_images_campaign__campaign_type___campaign_id__image_history_get
    intent: Get a campaign's image change history
    question: Which images has a campaign used over time?
  phrasing_ops: 5
  slug: pomo-campaign-images-api
- baseURL: https://api.usepomo.ai
  baseurl_source: declared
  description: The campaigns API from Pomo — 116 operation(s) for campaigns.
  name: Pomo Campaigns API
  slug: pomo-campaigns-api
- baseURL: https://api.usepomo.ai
  baseurl_source: declared
  description: The change-management API from Pomo — 10 operation(s) for change-management.
  name: Pomo Change Management API
  phrasing_intents:
  - id: get_settings_api_change_management_settings_get
    intent: Get change management settings
    question: Is change management enabled for my organization?
  - id: update_settings_api_change_management_settings_put
    intent: Update change management settings
    question: How do I turn on enforce-writes for change management?
  - id: get_approval_groups_api_change_management_approval_groups_get
    intent: List change management approval groups
    question: Which approval groups exist for change requests?
  - id: create_approval_group_api_change_management_approval_groups_post
    intent: Create a change management approval group
    question: How do I create an approval group for a new product team?
  - id: update_approval_group_api_change_management_approval_groups__group_id__put
    intent: Rename or describe an approval group
    question: Can I rename an existing approval group?
  - id: delete_approval_group_api_change_management_approval_groups__group_id__delete
    intent: Delete an approval group
    question: How do I remove an approval group no team uses?
  - id: set_approval_group_members_api_change_management_approval_groups__group_id__members_put
    intent: Set members of an approval group
    question: How do I assign users to an approval group?
  - id: create_request_api_change_management_requests_post
    intent: Submit a change request
    question: How do I submit a change request for a new company profile?
  phrasing_ops: 14
  slug: pomo-change-management-api
- baseURL: https://api.usepomo.ai
  baseurl_source: declared
  description: The chat API from Pomo — 5 operation(s) for chat.
  name: Pomo Chat API
  phrasing_intents:
  - id: agentic_chat_with_files_api_chat_agentic_with_files_post
    intent: Chat with files and conversation history
    question: How do I upload files so Claude can analyze them in a chat?
  - id: share_chat_file_api_chat_files__file_id__share_post
    intent: Share a chat-uploaded file to the library
    question: How do I make a file I uploaded in chat visible to everyone?
  - id: unshare_file_api_chat_files__file_id__share_delete
    intent: Stop sharing a chat file
    question: How do I hide a file I shared in chat from the library?
  - id: delete_file_api_chat_files__file_id__delete
    intent: Delete a chat file permanently
    question: How do I permanently delete a file I uploaded in chat?
  - id: get_shared_files_api_chat_shared_files_get
    intent: List shared files in the Knowledge Base
    question: Which files are shared in the Knowledge Base?
  - id: upload_to_knowledge_base_api_chat_knowledge_base_upload_post
    intent: Upload files to the Knowledge Base
    question: How do I upload files so they're immediately available in the Knowledge Base?
  phrasing_ops: 6
  slug: pomo-chat-api
- baseURL: https://api.usepomo.ai
  baseurl_source: declared
  description: The company-profile-access API from Pomo — 3 operation(s) for company-profile-access.
  name: Pomo Company Profile Access API
  phrasing_intents:
  - id: list_project_access_api_company_profile_access__profile_id__access_get
    intent: List who has access to a project
    question: Who currently has access to a project?
  - id: grant_project_access_api_company_profile_access__profile_id__access_post
    intent: Grant a user access to a project
    question: How do I give a user access to a company profile project?
  - id: update_project_access_api_company_profile_access__profile_id__access__user_id__put
    intent: Change a user's project access role
    question: How do I change a user's role on a project?
  - id: revoke_project_access_api_company_profile_access__profile_id__access__user_id__delete
    intent: Revoke a user's project access
    question: How do I remove a user's access to a project?
  - id: bulk_grant_project_access_api_company_profile_access__profile_id__access_bulk_post
    intent: Grant project access to many users at once
    question: Can I give project access to several users in one request?
  phrasing_ops: 5
  slug: pomo-company-profile-access-api
- baseURL: https://api.usepomo.ai
  baseurl_source: declared
  description: The company-profile API from Pomo — 17 operation(s) for company-profile.
  name: Pomo Company Profile API
  phrasing_intents:
  - id: get_company_profiles_api_company_profile__get
    intent: List company profiles in my organization
    question: Which company profiles can I see in my organization?
  - id: create_company_profile_api_company_profile__post
    intent: Create a company profile
    question: How do I create a new company profile for a project?
  - id: get_company_profile_summaries_api_company_profile_summaries_get
    intent: List company profile summaries
    question: What company profile summaries are in my workspace navigation?
  - id: get_company_profile_by_id_api_company_profile__profile_id__get
    intent: Get a company profile
    question: How do I view one company profile by ID?
  - id: update_company_profile_api_company_profile__profile_id__put
    intent: Update a company profile
    question: How do I edit an existing company profile?
  - id: delete_company_profile_api_company_profile__profile_id__delete
    intent: Permanently delete a company profile
    question: How do I permanently delete a company profile?
  - id: update_company_profile_status_api_company_profile__profile_id__status_patch
    intent: Archive or restore a company profile
    question: How do I archive a company profile?
  - id: add_company_message_api_company_profile__profile_id__company_messages_post
    intent: Add a message to a company profile
    question: How do I add a message to a company profile?
  phrasing_ops: 21
  slug: pomo-company-profile-api
- baseURL: https://api.usepomo.ai
  baseurl_source: declared
  description: The competitive-gap-analysis API from Pomo — 8 operation(s) for competitive-gap-analysis.
  name: Pomo Competitive Gap Analysis API
  phrasing_intents:
  - id: get_gap_analysis_api_competitive_gap_analysis__company_profile_id__get
    intent: Get a company's competitive gap analysis
    question: What does my company's competitive gap analysis show?
  - id: get_gap_analysis_dashboard_api_competitive_gap_analysis__company_profile_id__dashboard_summary_get
    intent: Get gap analysis data for the dashboard
    question: What does the gap analysis dashboard show?
  - id: get_analysis_versions_api_competitive_gap_analysis__company_profile_id__versions_get
    intent: List past gap analyses for a company
    question: Which competitive gap analysis versions exist for a company profile?
  - id: generate_gap_analysis_api_competitive_gap_analysis__company_profile_id__generate_post
    intent: Generate a competitive gap analysis
    question: How do I run a full competitive gap analysis on my company?
  - id: regenerate_gap_analysis_api_competitive_gap_analysis__company_profile_id__regenerate_post
    intent: Regenerate a gap analysis
    question: Can I create a new version of the gap analysis?
  - id: get_strategic_campaigns_api_competitive_gap_analysis__company_profile_id__strategic_campaigns_get
    intent: Get strategic campaign recommendations
    question: What strategic campaigns does the gap analysis recommend?
  - id: get_competitor_insights_api_competitive_gap_analysis__company_profile_id__competitor_insights_get
    intent: Get competitor insights
    question: What do my competitors' product offerings look like compared to mine?
  - id: generate_simple_campaign_recommendations_api_competitive_gap_analysis__company_profile_id__generate_simple_campaigns_post
    intent: Generate quick campaign ideas from audience and goal
    question: Can I get 5-8 campaign ideas based on my goal and audience?
  phrasing_ops: 8
  slug: pomo-competitive-gap-analysis-api
- baseURL: https://api.usepomo.ai
  baseurl_source: declared
  description: The competitor-ad-insights API from Pomo — 3 operation(s) for competitor-ad-insights.
  name: Pomo Competitor Ad Insights API
  phrasing_intents:
  - id: analyze_competitor_ads_api_competitor_ad_insights__competitor_id__analyze_post
    intent: Analyze a competitor's ads for insights
    question: How do I get ad insights for a competitor's text and display ads?
  - id: get_latest_ad_insights_api_competitor_ad_insights__competitor_id__latest_get
    intent: Get the latest ad insights for a competitor
    question: What are the most recent ad insights for a competitor?
  - id: get_ad_insights_history_api_competitor_ad_insights__competitor_id__history_get
    intent: Get a competitor's ad insights history
    question: Can I see how a competitor's ad insights have changed over time?
  phrasing_ops: 3
  slug: pomo-competitor-ad-insights-api
- baseURL: https://api.usepomo.ai
  baseurl_source: declared
  description: The competitor-tracking API from Pomo — 23 operation(s) for competitor-tracking.
  name: Pomo Competitor Tracking API
  phrasing_intents:
  - id: setup_competitors_api_competitor_tracking_setup_post
    intent: Add competitors to tracking
    question: How do I add several competitor websites to tracking at once?
  - id: list_competitors_api_competitor_tracking_list_get
    intent: List tracked competitors
    question: Which competitors am I currently tracking?
  - id: list_competitor_statuses_api_competitor_tracking_status_get
    intent: Check scan status of tracked competitors
    question: Which of my tracked competitors are still being scanned?
  - id: get_onboarding_ads_preview_api_competitor_tracking_onboarding_ads_preview_get
    intent: Preview onboarding ads for competitors
    question: What ads should I expect to see in the onboarding ads preview?
  - id: scan_competitor_api_competitor_tracking_scan__competitor_id__post
    intent: Scan a competitor for new campaigns
    question: How do I look for new ads a competitor is running?
  - id: get_competitor_details_batch_api_competitor_tracking_details_batch_get
    intent: Fetch detailed info for several competitors
    question: Can I get detailed competitor info for many competitors in one request?
  - id: get_competitor_details_api_competitor_tracking__competitor_id__get
    intent: Get detailed info for one competitor
    question: What campaigns does a specific competitor run?
  - id: delete_competitor_api_competitor_tracking__competitor_id__delete
    intent: Soft-delete a competitor (legacy)
    question: Is there an older legacy endpoint that soft-deletes a competitor?
  phrasing_ops: 24
  slug: pomo-competitor-tracking-api
- baseURL: https://api.usepomo.ai
  baseurl_source: declared
  description: The consumer-group API from Pomo — 6 operation(s) for consumer-group.
  name: Pomo Consumer Group API
  phrasing_intents:
  - id: create_user_group_api_consumer_group_create_group_post
    intent: Create a consumer group
    question: How do I create a new consumer group for my company?
  - id: fetch_consumer_groups_api_consumer_group_fetch_groups_get
    intent: List consumer groups
    question: What consumer groups exist for my company?
  - id: delete_consumer_group_api_consumer_group_delete_group__group_id__delete
    intent: Delete a consumer group
    question: How do I delete a consumer group and its consumers?
  - id: upload_consumers_to_group_api_consumer_group_upload_consumers__group_id__post
    intent: Upload consumers to a group
    question: How do I bulk add consumers to a consumer group?
  - id: remove_consumers_from_group_api_consumer_group_remove_consumers__group_id__post
    intent: Remove specific consumers from a group
    question: How do I take certain consumers out of a consumer group?
  - id: get_consumers_api_consumer_group_get_consumers__group_id__get
    intent: List consumers in a group
    question: Who are the consumers in a consumer group?
  phrasing_ops: 6
  slug: pomo-consumer-group-api
- baseURL: https://api.usepomo.ai
  baseurl_source: declared
  description: The contact-submissions API from Pomo — 2 operation(s) for contact-submissions.
  name: Pomo Contact Submissions API
  phrasing_intents:
  - id: create_contact_submission_api_contact_submissions_post
    intent: Submit a sales contact form
    question: How do I send a sales contact form from my website?
  - id: confirm_demo_scheduling_api_contact_submissions__submission_id__confirm_scheduling_post
    intent: Confirm a demo was scheduled
    question: How do I send the demo email after a user picks a time?
  phrasing_ops: 2
  slug: pomo-contact-submissions-api
- baseURL: https://api.usepomo.ai
  baseurl_source: declared
  description: The content-editing API from Pomo — 3 operation(s) for content-editing.
  name: Pomo Content Editing API
  phrasing_intents:
  - id: edit_image_api_content_editing_edit_image_post
    intent: Edit an existing image with a prompt
    question: How do I change an existing photo with an AI prompt?
  - id: generate_image_api_content_editing_generate_image_post
    intent: Generate a new image from a text prompt
    question: Can I generate a new image from a text prompt?
  - id: generate_ideas_api_content_editing_generate_ideas_get
    intent: Generate creative image editing ideas
    question: What creative edits can I try on my existing images?
  phrasing_ops: 3
  slug: pomo-content-editing-api
- baseURL: https://api.usepomo.ai
  baseurl_source: declared
  description: The credits API from Pomo — 7 operation(s) for credits.
  name: Pomo Credits API
  phrasing_intents:
  - id: purchase_credits_api_payment_credits_purchase_post
    intent: Buy ad credits
    question: How do I buy more ad credits for my organization?
  - id: get_credit_balance_api_payment_credits_balance_get
    intent: Check my ad credit balance
    question: How many ad credits does my organization have left?
  - id: calculate_ad_charge_api_payment_credits_calculate_charge_post
    intent: Estimate an ad campaign's credit cost
    question: How many credits will a campaign with a given budget cost?
  - id: get_credit_transactions_api_payment_credits_transactions_get
    intent: List ad credit transactions
    question: What ad credit transactions has my organization had?
  - id: create_credit_hold_api_payment_credits_hold_post
    intent: Reserve credits for a campaign launch
    question: How do I reserve credits before launching an ad campaign?
  - id: capture_credit_hold_api_payment_credits_capture_post
    intent: Charge the credits reserved for a campaign
    question: How do I finalize the charge on a credit hold after a campaign launches?
  - id: release_credit_hold_api_payment_credits_release_post
    intent: Release a credit hold
    question: How do I release a credit hold when a campaign launch fails?
  phrasing_ops: 7
  slug: pomo-credits-api
- baseURL: https://api.usepomo.ai
  baseurl_source: declared
  description: The crm API from Pomo — 5 operation(s) for crm.
  name: Pomo CRM API
  phrasing_intents:
  - id: sync_people_to_hubspot_api_crm_sync_hubspot_post
    intent: Sync people to HubSpot
    question: How do I push my people into HubSpot?
  - id: get_audiences_api_crm_audiences_get
    intent: List CRM audiences
    question: What audiences exist in the CRM?
  - id: add_to_audience_api_crm_audiences_add_post
    intent: Add people to an audience
    question: How do I add people to a CRM audience?
  - id: get_crm_settings_api_crm_settings_get
    intent: Get CRM sync settings
    question: What CRM sync settings are configured?
  - id: update_crm_settings_api_crm_settings_put
    intent: Update CRM sync settings
    question: How do I require approval for CRM syncs?
  - id: get_approver_group_api_crm_approver_group_get
    intent: Get the CRM sync approver group
    question: Who approves HubSpot syncs?
  phrasing_ops: 6
  slug: pomo-crm-api
- baseURL: https://api.usepomo.ai
  baseurl_source: declared
  description: The crm-b2b-leads API from Pomo — 7 operation(s) for crm-b2b-leads.
  name: Pomo CRM B2b Leads API
  phrasing_intents:
  - id: search_b2b_leads_api_crm_b2b_leads_searches_post
    intent: Search B2B leads
    question: How do I find B2B leads matching a company name or industry?
  - id: list_b2b_lead_searches_api_crm_b2b_leads_searches_get
    intent: List saved B2B lead searches
    question: Which B2B lead searches have I saved?
  - id: get_b2b_lead_search_api_crm_b2b_leads_searches__search_id__get
    intent: Get a B2B lead search
    question: What did my saved B2B lead search find?
  - id: hydrate_b2b_lead_emails_api_crm_b2b_leads_searches__search_id__hydrate_emails_post
    intent: Fill in email addresses for B2B leads
    question: How do I get email addresses for the B2B leads found in a search?
  - id: expand_b2b_account_contacts_api_crm_b2b_leads_searches__search_id__accounts__account_key__contacts_post
    intent: Expand contacts for one B2B account
    question: How do I get the contact people for a company found in a lead search?
  - id: draft_b2b_lead_email_api_crm_b2b_leads_searches__search_id__candidates__candidate_id__draft_post
    intent: Draft an email to a B2B lead
    question: How do I draft a personalized email to a B2B lead candidate?
  - id: save_b2b_lead_candidate_api_crm_b2b_leads_searches__search_id__candidates__candidate_id__save_post
    intent: Save a B2B lead candidate
    question: How do I save a B2B lead candidate so it shows up in my prospects?
  - id: update_b2b_prospect_draft_api_crm_b2b_leads_prospects__prospect_id__draft_put
    intent: Edit a B2B prospect email draft
    question: How do I change the subject or body of a prospect email draft?
  phrasing_ops: 8
  slug: pomo-crm-b2b-leads-api
- baseURL: https://api.usepomo.ai
  baseurl_source: declared
  description: The crm-people API from Pomo — 6 operation(s) for crm-people.
  name: Pomo CRM People API
  phrasing_intents:
  - id: list_crm_people_api_crm_people_get
    intent: List unified people in the CRM
    question: Who are the people in my unified CRM?
  - id: export_crm_people_api_crm_people_export_get
    intent: Export all people as CSV
    question: Can I download every person in the CRM as one CSV?
  - id: get_crm_person_api_crm_people__person_ref__get
    intent: Get a unified person
    question: What does the unified record show for one person?
  - id: mark_person_contacted_api_crm_people__person_ref__contacted_post
    intent: Log a manual contacted touch
    question: How do I record that I contacted a person?
  - id: unmark_person_contacted_api_crm_people__person_ref__contacted_delete
    intent: Clear a contacted touch
    question: Can I undo a contact touch I logged?
  - id: set_person_stage_api_crm_people__person_ref__stage_put
    intent: Manually set a person's stage
    question: How do I move a person to a stage manually?
  - id: clear_person_stage_api_crm_people__person_ref__stage_delete
    intent: Clear a manual stage override
    question: Can I go back to the auto-derived stage?
  - id: split_person_source_api_crm_people__person_ref__split_post
    intent: Split a source out of a merged person
    question: How do I split one source out of a merged person?
  phrasing_ops: 9
  slug: pomo-crm-people-api
- baseURL: https://api.usepomo.ai
  baseurl_source: declared
  description: The Dayparting API from Pomo — 6 operation(s) for dayparting.
  name: Pomo Dayparting API
  phrasing_intents:
  - id: configure_campaign_dayparting_api_campaigns_dayparting_campaigns__campaign_id__configure_post
    intent: Configure dayparting for a campaign
    question: How do I set up dayparting for a campaign on a given platform?
  - id: get_dayparting_status_api_campaigns_dayparting_campaigns__campaign_id__status_get
    intent: Check a campaign's dayparting status
    question: Is dayparting currently running for my campaign?
  - id: disable_dayparting_api_campaigns_dayparting_campaigns__campaign_id__disable_delete
    intent: Disable dayparting on a campaign
    question: How do I turn off dayparting for a campaign?
  - id: check_meta_rules_health_api_campaigns_dayparting_meta__ad_id__health_get
    intent: Check Meta rules health for an ad
    question: Are the Meta rules for an ad healthy?
  - id: cleanup_meta_rules_api_campaigns_dayparting_meta__ad_id__cleanup_delete
    intent: Clean up Meta rules for an ad
    question: How do I clean up stale Meta rules for an ad?
  - id: get_dayparting_performance_api_campaigns_dayparting_performance__campaign_id__get
    intent: Get a campaign's dayparting performance
    question: How is dayparting performing for my campaign?
  phrasing_ops: 6
  slug: pomo-dayparting-api
- baseURL: https://api.usepomo.ai
  baseurl_source: declared
  description: The debug API from Pomo — 1 operation(s) for debug.
  name: Pomo Debug API
  phrasing_intents:
  - id: check_signed_urls_config_api_debug_signed_urls_config_get
    intent: Check signed URL configuration
    question: Are signed URLs configured correctly?
  phrasing_ops: 1
  slug: pomo-debug-api
- baseURL: https://api.usepomo.ai
  baseurl_source: declared
  description: The document-jobs API from Pomo — 4 operation(s) for document-jobs.
  name: Pomo Document Jobs API
  phrasing_intents:
  - id: list_document_jobs_api_document_jobs_get
    intent: List document jobs
    question: Which documents are waiting to be signed for a company profile?
  - id: get_document_job_api_document_jobs__job_id__get
    intent: Get a document job
    question: What is the status of one document signing job?
  - id: sign_document_download_api_document_jobs__job_id__sign_get
    intent: Download a signed document
    question: How do I download the signed version of a document?
  - id: get_document_preview_html_api_document_jobs__job_id__preview_html_get
    intent: Get a document preview
    question: Can I see a preview of a document before signing?
  phrasing_ops: 4
  slug: pomo-document-jobs-api
- baseURL: https://api.usepomo.ai
  baseurl_source: declared
  description: The earned-media API from Pomo — 17 operation(s) for earned-media.
  name: Pomo Earned Media API
  phrasing_intents:
  - id: list_earned_media_projects_api_earned_media_projects_get
    intent: List earned media projects
    question: Which earned media projects are in progress?
  - id: create_earned_media_project_api_earned_media_projects_post
    intent: Create an earned media project
    question: How do I start a new earned media project?
  - id: get_earned_media_project_api_earned_media_projects__project_id__get
    intent: Get an earned media project
    question: What are the details of a specific earned media project?
  - id: update_earned_media_project_api_earned_media_projects__project_id__patch
    intent: Update an earned media project
    question: Can I change the objective or primary angle of an existing earned media project?
  - id: archive_earned_media_project_api_earned_media_projects__project_id__archive_post
    intent: Archive an earned media project
    question: How do I retire a story I'm no longer pursuing?
  - id: generate_earned_media_project_api_earned_media_projects__project_id__generate_post
    intent: Generate an earned media project
    question: How do I generate the story drafts for an earned media project?
  - id: refresh_earned_media_research_api_earned_media_projects__project_id__refresh_research_post
    intent: Refresh an earned media project's research
    question: Can I refresh the research behind an earned media project?
  - id: save_earned_media_draft_api_earned_media_projects__project_id__drafts__draft_id__put
    intent: Save an earned media draft
    question: How do I save a headline and body for an earned media draft?
  phrasing_ops: 20
  slug: pomo-earned-media-api
- baseURL: https://api.usepomo.ai
  baseurl_source: declared
  description: The Email Campaigns API from Pomo — 14 operation(s) for email campaigns.
  name: Pomo Email Campaigns API
  phrasing_intents:
  - id: edit_campaign_image_api_campaigns_email_edit_image_post
    intent: Edit an email campaign's supporting image
    question: How do I change the text or design on a supporting image in an email campaign?
  - id: edit_campaign_content_api_campaigns_email_edit_content_post
    intent: Edit an email campaign's content
    question: How do I rewrite the body text of an email campaign?
  - id: delete_campaign_image_api_campaigns_email_delete_image_delete
    intent: Delete a campaign supporting image
    question: How do I remove a supporting image from an email campaign?
  - id: upload_email_campaign_image_general_api_campaigns_email_upload_image_post
    intent: Upload an email campaign image (general)
    question: How do I upload a new image for an email campaign through the general endpoint?
  - id: upload_campaign_image_api_campaigns_email_upload_campaign_image_post
    intent: Upload a campaign image (manual edit)
    question: How do I upload a new image for a campaign idea when editing it manually?
  - id: upload_campaign_images_api_campaigns_email_upload_campaign_images_post
    intent: Upload up to 15 campaign images
    question: Can I upload several images for a campaign idea in one request?
  - id: fetch_all_email_campaigns_api_campaigns_email_get
    intent: List email campaigns
    question: What email campaigns do I have?
  - id: create_email_campaign_api_campaigns_email_post
    intent: Create an email campaign
    question: How do I create a new email campaign from scratch?
  phrasing_ops: 15
  slug: pomo-email-campaigns-api
- baseURL: https://api.usepomo.ai
  baseurl_source: declared
  description: The Email Campaigns V2 API from Pomo — 8 operation(s) for email campaigns v2.
  name: Pomo Email Campaigns V2 API
  phrasing_intents:
  - id: preview_campaign_api_email_campaigns_v2_preview_post
    intent: Preview an email campaign
    question: How do I see how a campaign will look with sample personalization?
  - id: send_test_emails_api_email_campaigns_v2_test_post
    intent: Send test emails to addresses
    question: How do I send a test email of a campaign to specific addresses?
  - id: send_campaign_api_email_campaigns_v2_send_post
    intent: Send a campaign to consumers
    question: How do I send a campaign to a group of consumers?
  - id: update_workflow_status_api_email_campaigns_v2_workflow_status_put
    intent: Change a campaign's workflow status
    question: How do I move a campaign to a new workflow status?
  - id: validate_personalization_api_email_campaigns_v2_validate_personalization_post
    intent: Validate personalization variables
    question: Which personalization variables are available in a campaign template?
  - id: get_campaign_performance_api_email_campaigns_v2__campaign_id__performance_get
    intent: Get a campaign's performance metrics
    question: What are the open and click metrics for a campaign?
  - id: get_campaign_insights_api_email_campaigns_v2__campaign_id__insights_get
    intent: Get AI insights for a campaign
    question: What does AI recommend to improve a campaign's performance?
  - id: complete_ab_test_api_email_campaigns_v2__campaign_id__complete_ab_test_post
    intent: Complete an A/B test and send the winner
    question: How do I end an A/B test and send the winning variant to the holdout?
  phrasing_ops: 8
  slug: pomo-email-campaigns-v2-api
- baseURL: https://api.usepomo.ai
  baseurl_source: declared
  description: The experiment-packages API from Pomo — 5 operation(s) for experiment-packages.
  name: Pomo Experiment Packages API
  phrasing_intents:
  - id: create_experiment_package_api_experiment_packages_post
    intent: Create an experiment package
    question: How do I save a test package from a tuned preview?
  - id: list_experiment_packages_api_experiment_packages_get
    intent: List experiment packages
    question: Which test packages have I created?
  - id: compute_experiment_package_readout_api_experiment_packages__package_id__readout_post
    intent: Compute a test package's readout
    question: How do I compute lift from a post-test upload?
  - id: get_experiment_package_api_experiment_packages__package_id__get
    intent: Get an experiment package
    question: What budget and variants does a test package have?
  - id: remove_experiment_package_campaign_api_experiment_packages__package_id__campaigns__campaign_id__delete
    intent: Remove a test package's campaign
    question: How do I delete one launched version's campaign from a test?
  - id: refresh_experiment_package_campaign_api_experiment_packages__package_id__campaigns__campaign_id__refresh_post
    intent: Regenerate one test package version
    question: How do I regenerate just one version of a test package?
  phrasing_ops: 6
  slug: pomo-experiment-packages-api
- baseURL: https://api.usepomo.ai
  baseurl_source: declared
  description: The external-platform API from Pomo — 175 operation(s) for external-platform.
  name: Pomo External Platform API
  slug: pomo-external-platform-api
- baseURL: https://api.usepomo.ai
  baseurl_source: declared
  description: The feedback API from Pomo — 4 operation(s) for feedback.
  name: Pomo Feedback API
  phrasing_intents:
  - id: create_bug_report_api_feedback_bug_report_post
    intent: Submit a bug report with diagnostics
    question: How do I report a bug along with browser diagnostics?
  - id: create_feedback_api_feedback_post
    intent: Submit feedback
    question: How do I report a bug or request a feature?
  - id: list_my_feedback_api_feedback_get
    intent: List my feedback submissions
    question: What feedback have I submitted?
  - id: upload_screenshot_api_feedback_screenshot_post
    intent: Upload a screenshot for feedback
    question: How do I attach a screenshot to feedback?
  - id: get_feedback_api_feedback__feedback_id__get
    intent: Get a feedback submission
    question: What did I write in a particular feedback submission?
  phrasing_ops: 5
  slug: pomo-feedback-api
- baseURL: https://api.usepomo.ai
  baseurl_source: declared
  description: The feeling-lucky API from Pomo — 1 operation(s) for feeling-lucky.
  name: Pomo Feeling Lucky API
  phrasing_intents:
  - id: lucky_pick_api_feeling_lucky_pick_post
    intent: Pick the best candidate from a list
    question: How does the Feeling Lucky flow pick the best audience or campaign idea?
  phrasing_ops: 1
  slug: pomo-feeling-lucky-api
- baseURL: https://api.usepomo.ai
  baseurl_source: declared
  description: The first-party-data API from Pomo — 9 operation(s) for first-party-data.
  name: Pomo First Party Data API
  phrasing_intents:
  - id: profile_first_party_data_file_api_first_party_data_profile_post
    intent: Preview a first-party data file
    question: Can I see how my first-party data file maps before I import it?
  - id: list_first_party_data_uploads_api_first_party_data_uploads_get
    intent: List first-party data uploads
    question: Which first-party data uploads have I made?
  - id: create_first_party_data_upload_api_first_party_data_uploads_post
    intent: Import a first-party data file
    question: How do I import a first-party data file after confirming its mapping?
  - id: create_first_party_data_upload_async_job_api_first_party_data_uploads_async_post
    intent: Import first-party data in the background
    question: Can first-party data be enriched in the background after import?
  - id: delete_first_party_data_upload_api_first_party_data_uploads__upload_id__delete
    intent: Delete a first-party data upload
    question: Can I delete a first-party data import?
  - id: get_first_party_data_upload_api_first_party_data_uploads__upload_id__get
    intent: Get a first-party data upload
    question: What's the status of a first-party data import?
  - id: update_first_party_coverage_policy_api_first_party_data_uploads__upload_id__coverage_policy_put
    intent: Set coverage thresholds for a first-party upload
    question: How do I change the weeks of supply coverage thresholds for a first-party upload?
  - id: update_first_party_buyer_target_api_first_party_data_uploads__upload_id__buyer_target_put
    intent: Set a first-party buyer target
    question: How do I set the unit-per-store-per-week target a retail buyer expects?
  phrasing_ops: 11
  slug: pomo-first-party-data-api
- baseURL: https://api.usepomo.ai
  baseurl_source: declared
  description: The gallery API from Pomo — 12 operation(s) for gallery.
  name: Pomo Gallery API
  phrasing_intents:
  - id: get_gallery_images_api_gallery_images_get
    intent: List images in the creative gallery
    question: Which images are in my company's creative gallery?
  - id: get_gallery_image_api_gallery_images__image_id__get
    intent: Get one gallery image
    question: What are the details of a specific gallery image?
  - id: update_gallery_image_api_gallery_images__image_id__put
    intent: Update a gallery image's metadata
    question: How do I rename or retag a gallery image?
  - id: delete_gallery_image_api_gallery_images__image_id__delete
    intent: Delete a gallery image
    question: How do I remove an image from the gallery?
  - id: get_gallery_image_preview_api_gallery_images__image_id__preview_get
    intent: Get a preview of a gallery image
    question: Can I get a preview of a gallery image for a creative brief?
  - id: get_gallery_video_playback_api_gallery_images__image_id__media_playback_get
    intent: Get a short-lived playback URL for a video
    question: How do I get a short-lived link to play a gallery video?
  - id: stream_gallery_video_api_gallery_images__image_id__media_get
    intent: Stream a gallery video
    question: Can I stream a gallery video with range requests?
  - id: analyze_gallery_image_for_campaign_api_gallery_images__image_id__campaign_asset_intelligence_post
    intent: Score a gallery image for a campaign
    question: How do I score a gallery image as creative for a campaign idea?
  phrasing_ops: 14
  slug: pomo-gallery-api
- baseURL: https://api.usepomo.ai
  baseurl_source: declared
  description: The gallery-media API from Pomo — 1 operation(s) for gallery-media.
  name: Pomo Gallery Media API
  phrasing_intents:
  - id: stream_gallery_video_playback_api_gallery_media__image_id__get
    intent: Stream a gallery video
    question: How do I stream a video from the gallery?
  phrasing_ops: 1
  slug: pomo-gallery-media-api
- baseURL: https://api.usepomo.ai
  baseurl_source: declared
  description: The google_display_campaigns API from Pomo — 6 operation(s) for google_display_campaigns.
  name: Pomo Google Display Campaigns API
  phrasing_intents:
  - id: get_google_display_campaigns_api_campaigns_online_ads_google_display_campaigns_get
    intent: List Google Display campaigns
    question: Which Google Display campaigns are running?
  - id: get_google_display_campaign_api_campaigns_online_ads_google_display_campaign__campaign_id__get
    intent: Get a Google Display campaign
    question: What are the settings of one Google Display campaign?
  - id: update_google_display_campaign_api_campaigns_online_ads_google_display_update_campaign_put
    intent: Update a Google Display campaign
    question: How do I change the headline or description of a display ad?
  - id: generate_google_display_variation_api_campaigns_online_ads_google_display_generate_variation__ad_id__post
    intent: Generate a variation of a Google Display ad
    question: Can I get a new variation of an existing Google Display ad?
  - id: edit_google_display_image_api_campaigns_online_ads_google_display_edit_image_post
    intent: Edit a Google Display image
    question: How do I edit the image of a Google Display ad?
  - id: upload_google_display_image_api_campaigns_online_ads_google_display_upload_image_post
    intent: Upload a Google Display image
    question: How do I upload a new image for a Google Display ad?
  phrasing_ops: 6
  slug: pomo-google-display-campaigns-api
- baseURL: https://api.usepomo.ai
  baseurl_source: declared
  description: The google_search_campaigns API from Pomo — 4 operation(s) for google_search_campaigns.
  name: Pomo Google Search Campaigns API
  phrasing_intents:
  - id: get_google_search_campaigns_api_campaigns_online_ads_google_search_campaigns_get
    intent: List Google Search campaigns
    question: Which Google Search campaigns are running on my account?
  - id: get_google_search_campaign_api_campaigns_online_ads_google_search_campaign__campaign_id__get
    intent: Get a Google Search campaign
    question: What are the settings of one Google Search campaign?
  - id: update_google_search_campaign_api_campaigns_online_ads_google_search_update_campaign_put
    intent: Update a Google Search campaign
    question: How do I change the headline or description of a Google Search ad?
  - id: generate_google_search_variation_api_campaigns_online_ads_google_search_generate_variation__ad_id__post
    intent: Generate a variation of a Google Search ad
    question: Can I get a new headline variation for an existing Google Search ad?
  phrasing_ops: 4
  slug: pomo-google-search-campaigns-api
- baseURL: https://api.usepomo.ai
  baseurl_source: declared
  description: The Google Video Ads API from Pomo — 6 operation(s) for google video ads.
  name: Pomo Google Video Ads API
  phrasing_intents:
  - id: create_google_video_ad_campaign_api_campaigns_online_ads_google_video_post
    intent: Create a Google video ad campaign
    question: How do I launch a Google video ad campaign?
  - id: get_google_video_campaigns_api_campaigns_online_ads_google_video_get
    intent: List Google video ad campaigns
    question: Which Google video ad campaigns are running right now?
  - id: get_google_video_ad_campaigns_api_campaigns_online_ads_google_video_all_get
    intent: List all Google video ad campaigns
    question: What video campaigns have I created across all accounts?
  - id: get_google_video_ad_campaign_api_campaigns_online_ads_google_video__ad_id__get
    intent: Get a Google video ad campaign
    question: What are the details of one Google video ad campaign?
  - id: delete_google_video_ad_campaign_api_campaigns_online_ads_google_video_campaign__campaign_id__delete
    intent: Delete a Google video ad campaign
    question: How do I delete a Google video ad campaign?
  - id: create_google_video_ad_variation_api_campaigns_online_ads_google_video_generate_variation__ad_id__post
    intent: Generate a variation of a video ad
    question: Can I get a new variation of an existing Google video ad?
  - id: update_google_video_ad_campaign_api_campaigns_online_ads_google_video_update_campaign_put
    intent: Update a Google video ad campaign
    question: How do I change the headline or budget of a Google video ad campaign?
  phrasing_ops: 7
  slug: pomo-google-video-ads-api
- baseURL: https://api.usepomo.ai
  baseurl_source: declared
  description: The GPT Backend API API from Pomo — 1 operation(s) for gpt backend api.
  name: Pomo GPT Backend API
  phrasing_intents:
  - id: root__get
    intent: Check the GPT backend root
    question: Is the GPT backend up and reachable?
  phrasing_ops: 1
  slug: pomo-gpt-backend-api-api
- baseURL: https://api.usepomo.ai
  baseurl_source: declared
  description: The guided-workflow API from Pomo — 10 operation(s) for guided-workflow.
  name: Pomo Guided Workflow API
  phrasing_intents:
  - id: preflight_landing_page_api_guided_workflow_landing_page_preflight_post
    intent: Check a landing page before generating ads
    question: Can I check a landing page for a product before generating ads for it?
  - id: start_target_audience_job_api_guided_workflow_generate_target_audience_job_post
    intent: Generate target audiences for a product
    question: How do I generate a target audience for a specific product offering?
  - id: check_integrations_api_guided_workflow_check_integrations_get
    intent: Check external platform integrations
    question: Which external platforms are integrated with my account?
  - id: get_audience_estimates_api_guided_workflow_audience_estimates_post
    intent: Estimate Meta and LinkedIn audience sizes
    question: How many people would see my ads in a given country or city?
  - id: create_social_post_campaign_api_guided_workflow_create_social_post_campaign_post
    intent: Generate social posts for a campaign
    question: How do I generate social posts for a campaign?
  - id: create_email_campaign_api_guided_workflow_create_email_campaign_post
    intent: Generate email campaign samples
    question: How do I generate email samples for a campaign?
  - id: create_ads_campaign_endpoint_api_guided_workflow_create_ads_campaign_post
    intent: Generate ads for a campaign
    question: How do I generate ads for a campaign?
  - id: finalize_video_campaign_api_guided_workflow_campaigns__campaign_id__generate_video_post
    intent: Finalize a draft video campaign
    question: How do I finalize a draft video campaign?
  phrasing_ops: 10
  slug: pomo-guided-workflow-api
- baseURL: https://api.usepomo.ai
  baseurl_source: declared
  description: The Health API from Pomo — 8 operation(s) for health.
  name: Pomo Health API
  phrasing_intents:
  - id: liveness_check_health_live_get
    intent: Check whether the process is alive
    question: Is the backend process still running?
  - id: readiness_check_health_ready_get
    intent: Check whether the app can accept traffic
    question: Can the app accept traffic right now?
  - id: health_check_health_get
    intent: Check basic health for load balancers
    question: Is the app responding and the database reachable?
  - id: detailed_health_check_health_detailed_get
    intent: Get a full health check for debugging
    question: Which database tables and Redis are checked in the detailed health check?
  - id: database_health_check_health_database_get
    intent: Check the database health
    question: Is the database connected and how are connection pool stats?
  - id: check_event_system_health_health_events_get
    intent: Check the event system health
    question: Is the event system working?
  - id: check_redis_health_health_events_redis_get
    intent: Check Redis connectivity
    question: Is Redis reachable and how fast is it?
  - id: check_sse_health_health_events_sse_get
    intent: Check SSE connection health
    question: Are the server-sent event connections healthy?
  phrasing_ops: 8
  slug: pomo-health-api
- baseURL: https://api.usepomo.ai
  baseurl_source: declared
  description: The image-operations API from Pomo — 2 operation(s) for image-operations.
  name: Pomo Image Operations API
  phrasing_intents:
  - id: replace_image_api_images_replace_post
    intent: Replace an image in GCS from data
    question: How do I swap an image in GCS for new image data?
  - id: replace_image_upload_api_images_replace_upload_post
    intent: Replace an image in GCS from an uploaded file
    question: How do I upload a new image file to replace an existing one in GCS?
  phrasing_ops: 2
  slug: pomo-image-operations-api
- baseURL: https://api.usepomo.ai
  baseurl_source: declared
  description: The images API from Pomo — 2 operation(s) for images.
  name: Pomo Images API
  phrasing_intents:
  - id: replace_image_api_images_replace_post
    intent: Replace an image in GCS with raw data
    question: How do I overwrite an image in GCS with image data I send in the request body?
  - id: replace_image_upload_api_images_replace_upload_post
    intent: Replace an image in GCS with an uploaded file
    question: How do I replace an image in GCS by uploading a file?
  phrasing_ops: 2
  slug: pomo-images-api
- baseURL: https://api.usepomo.ai
  baseurl_source: declared
  description: The influencer-campaigns API from Pomo — 14 operation(s) for influencer-campaigns.
  name: Pomo Influencer Campaigns API
  phrasing_intents:
  - id: get_active_influencer_campaign_api_influencer_campaigns_active_get
    intent: Get the active influencer campaign
    question: Which influencer campaign is currently active?
  - id: list_active_influencer_campaign_summaries_api_influencer_campaigns_active_summaries_get
    intent: List summaries of active influencer campaigns
    question: What are the summaries of my active influencer campaigns?
  - id: get_influencer_campaign_detail_api_influencer_campaigns__campaign_id__get
    intent: Get an influencer campaign's detail
    question: What are the full details of an influencer campaign?
  - id: update_influencer_campaign_api_influencer_campaigns__campaign_id__patch
    intent: Update an influencer campaign
    question: Can I change the budget or target markets of an existing campaign?
  - id: delete_influencer_campaign_api_influencer_campaigns__campaign_id__delete
    intent: Delete an influencer campaign
    question: How do I delete an influencer campaign?
  - id: create_influencer_campaign_api_influencer_campaigns_post
    intent: Create an influencer campaign
    question: How do I launch a new influencer campaign?
  - id: create_influencer_campaign_from_creator_list_api_influencer_campaigns_from_creator_list__list_id__post
    intent: Create a campaign from a creator list
    question: Can I build a campaign from a list of creators I already curated?
  - id: sync_influencer_campaign_from_source_creator_list_api_influencer_campaigns__campaign_id__source_list_sync_post
    intent: Sync a campaign with its source creator list
    question: Can I refresh a campaign's creators from the list it was built on?
  phrasing_ops: 16
  slug: pomo-influencer-campaigns-api
- baseURL: https://api.usepomo.ai
  baseurl_source: declared
  description: The influencer-discovery API from Pomo — 35 operation(s) for influencer-discovery.
  name: Pomo Influencer Discovery API
  phrasing_intents:
  - id: search_tiktok_challenge_endpoint_api_influencer_discovery_tiktok_challenges_get
    intent: Search TikTok challenges by keyword
    question: Which TikTok challenges exist around a given keyword?
  - id: search_tiktok_users_endpoint_api_influencer_discovery_tiktok_users_search_get
    intent: Search TikTok influencers by keyword
    question: Who are the TikTok creators matching a keyword?
  - id: get_tiktok_user_info_endpoint_api_influencer_discovery_tiktok_users_info_get
    intent: Get a TikTok user's profile info
    question: What are the basic details of a TikTok creator?
  - id: get_tiktok_user_posts_endpoint_api_influencer_discovery_tiktok_users_posts_get
    intent: Get a TikTok user's posts
    question: What videos has a TikTok creator posted?
  - id: search_instagram_hashtag_endpoint_api_influencer_discovery_instagram_hashtags_search_get
    intent: Search Instagram hashtags
    question: Which Instagram hashtags match a given hashtag?
  - id: search_instagram_users_endpoint_api_influencer_discovery_instagram_users_search_get
    intent: Search Instagram creators
    question: Who are the Instagram creators matching a keyword?
  - id: get_instagram_profile_endpoint_api_influencer_discovery_instagram_users_profile_get
    intent: Get an Instagram profile
    question: What are the details of an Instagram profile?
  - id: get_instagram_reels_endpoint_api_influencer_discovery_instagram_reels_get
    intent: Get an Instagram Reels video
    question: What are the details of a single Instagram Reels video?
  phrasing_ops: 40
  slug: pomo-influencer-discovery-api
- baseURL: https://api.usepomo.ai
  baseurl_source: declared
  description: The influencer-inventory API from Pomo — 8 operation(s) for influencer-inventory.
  name: Pomo Influencer Inventory API
  phrasing_intents:
  - id: search_influencer_inventory_api_influencer_inventory_search_post
    intent: Search the influencer inventory
    question: Which influencers match a keyword and platform?
  - id: discover_influencer_related_accounts_api_influencer_inventory_profiles_related_accounts_discover_post
    intent: Find accounts related to an influencer
    question: How do I find accounts that are related to a given influencer?
  - id: search_influencer_web_discovery_api_influencer_inventory_search_web_discovery_post
    intent: Search influencers by keyword across the web
    question: Can I find influencers by keyword across the web?
  - id: stream_influencer_web_discovery_api_influencer_inventory_search_web_discovery_stream_post
    intent: Stream influencer web discovery results
    question: How do I stream influencer discovery results as they come in?
  - id: analyze_influencer_inventory_search_query_api_influencer_inventory_search_analyze_query_post
    intent: Analyze an influencer search query
    question: What does an influencer search query mean?
  - id: stream_influencer_inventory_curated_lists_api_influencer_inventory_search_web_discovery_curated_lists_stream_post
    intent: Stream curated influencer lists
    question: How do I keep a curated influencer list generation alive?
  - id: get_influencer_inventory_curated_lists_api_influencer_inventory_search_web_discovery_curated_lists_post
    intent: Get influencer curated lists
    question: Can I fetch the curated influencer lists?
  - id: ingest_influencer_inventory_creator_api_influencer_inventory_creators_ingest_post
    intent: Ingest an influencer creator into the inventory
    question: How do I add an influencer to the inventory?
  phrasing_ops: 8
  slug: pomo-influencer-inventory-api
- baseURL: https://api.usepomo.ai
  baseurl_source: declared
  description: The legal API from Pomo — 1 operation(s) for legal.
  name: Pomo Legal API
  phrasing_intents:
  - id: get_latest_terms_of_service_api_legal_tos_latest_get
    intent: Get the latest terms of service
    question: What are the current terms of service?
  phrasing_ops: 1
  slug: pomo-legal-api
- baseURL: https://api.usepomo.ai
  baseurl_source: declared
  description: The limits API from Pomo — 1 operation(s) for limits.
  name: Pomo Limits API
  phrasing_intents:
  - id: get_company_profile_limits_api_limits_company_profile__profile_id__get
    intent: Get per-plan limits for a company profile
    question: What is the maximum number of company profiles allowed for my organization?
  phrasing_ops: 1
  slug: pomo-limits-api
- baseURL: https://api.usepomo.ai
  baseurl_source: declared
  description: The linkedin_image_campaigns API from Pomo — 4 operation(s) for linkedin_image_campaigns.
  name: Pomo Linkedin Image Campaigns API
  phrasing_intents:
  - id: get_linkedin_image_campaigns_api_campaigns_online_ads_linkedin_image_campaigns_get
    intent: List LinkedIn image campaigns
    question: Which image campaigns are running on LinkedIn?
  - id: get_linkedin_image_campaign_api_campaigns_online_ads_linkedin_image__campaign_id__get
    intent: Get one LinkedIn image campaign
    question: How do I see the details of a single LinkedIn image campaign?
  - id: get_linkedin_image_campaign_api_campaigns_online_ads_linkedin_image_campaign__campaign_id__get
    intent: Get a LinkedIn image campaign by its campaign ID
    question: Can I fetch a LinkedIn image campaign using its campaign ID?
  - id: update_linkedin_image_campaign_api_campaigns_online_ads_linkedin_image_update_campaign_put
    intent: Update a LinkedIn image campaign
    question: How do I change the headline or budget of an existing LinkedIn image campaign?
  phrasing_ops: 4
  slug: pomo-linkedin-image-campaigns-api
- baseURL: https://api.usepomo.ai
  baseurl_source: declared
  description: The linkedin_video_campaigns API from Pomo — 4 operation(s) for linkedin_video_campaigns.
  name: Pomo Linkedin Video Campaigns API
  phrasing_intents:
  - id: get_linkedin_video_campaigns_api_campaigns_online_ads_linkedin_video_campaigns_get
    intent: List LinkedIn video campaigns
    question: Which LinkedIn video campaigns are running?
  - id: get_linkedin_video_campaign_api_campaigns_online_ads_linkedin_video__campaign_id__get
    intent: Get a LinkedIn video campaign
    question: How do I look up one LinkedIn video campaign?
  - id: get_linkedin_video_campaign_api_campaigns_online_ads_linkedin_video_campaign__campaign_id__get
    intent: Get a LinkedIn video campaign by ad ID
    question: Can I fetch a video campaign by its ad ID?
  - id: update_linkedin_video_campaign_api_campaigns_online_ads_linkedin_video_update_campaign_put
    intent: Update a LinkedIn video campaign
    question: How do I change the headline of a LinkedIn video campaign?
  phrasing_ops: 4
  slug: pomo-linkedin-video-campaigns-api
- baseURL: https://api.usepomo.ai
  baseurl_source: declared
  description: The Llms.txt API from Pomo — 1 operation(s) for llms.txt.
  name: Pomo Llms.txt API
  phrasing_intents:
  - id: llms_txt_llms_txt_get
    intent: Serve the llms.txt file
    question: Where is the llms.txt file for AI crawlers?
  phrasing_ops: 1
  slug: pomo-llms-txt-api
- baseURL: https://api.usepomo.ai
  baseurl_source: declared
  description: The market-intelligence API from Pomo — 27 operation(s) for market-intelligence.
  name: Pomo Market Intelligence API
  phrasing_intents:
  - id: get_market_intelligence_api_market_intelligence_intelligence_get
    intent: Get market intelligence for a product offering
    question: What trends, threats and opportunities are showing up for one of my product offerings?
  - id: get_intelligence_report_dates_api_market_intelligence_intelligence_report_dates_get
    intent: List dates intelligence reports were generated
    question: On which dates were intelligence reports generated for a product offering?
  - id: get_google_trends_analysis_api_market_intelligence_google_trends_get
    intent: Get Google Trends analysis for the company
    question: What are the top Google Trends for my company over the last 30 days?
  - id: proxy_google_news_thumbnail_api_market_intelligence_google_news_thumbnail_get
    intent: Proxy a Google News thumbnail image
    question: How do I display a Google News thumbnail without a CORS error?
  - id: proxy_tiktok_video_thumbnail_api_market_intelligence_tiktok_video_thumbnail_get
    intent: Proxy a TikTok video thumbnail
    question: How do I get a TikTok video thumbnail without a CORS error?
  - id: get_trends_bundle_api_market_intelligence_trends_bundle_get
    intent: Get the Trends bundle
    question: Can I get all social and search trends in one cached request?
  - id: get_yelp_trends_analysis_api_market_intelligence_yelp_trends_get
    intent: Get Yelp trends analysis for the company
    question: What are the top Yelp trends for my company over the last 30 days?
  - id: get_amazon_trends_analysis_api_market_intelligence_amazon_trends_get
    intent: Get Amazon trends analysis for the company
    question: What are the top Amazon trends for my company over the last 30 days?
  phrasing_ops: 30
  slug: pomo-market-intelligence-api
- baseURL: https://api.usepomo.ai
  baseurl_source: declared
  description: The marketing-docs API from Pomo — 5 operation(s) for marketing-docs.
  name: Pomo Marketing Docs API
  phrasing_intents:
  - id: generate_pitch_deck_api_marketing_docs_gamma_deck_generate_post
    intent: Generate a pitch deck
    question: How do I generate a pitch deck for my product offerings?
  - id: get_pitch_deck_status_api_marketing_docs_gamma_deck_status_get
    intent: Check a pitch deck's generation status
    question: Has my pitch deck finished generating?
  - id: generate_market_opportunity_document_api_marketing_docs_market_opportunity_generate_post
    intent: Generate a market opportunity document
    question: How do I generate a market opportunity document from a JSON request?
  - id: generate_gtm_document_api_marketing_docs_gtm_generate_post
    intent: Generate a go-to-market document
    question: How do I generate a go-to-market document for my product?
  - id: download_pitch_deck_api_marketing_docs_gamma_deck_download_get
    intent: Download a generated pitch deck
    question: Can I download the pitch deck a marketing agent generated as PowerPoint or PDF?
  phrasing_ops: 5
  slug: pomo-marketing-docs-api
- baseURL: https://api.usepomo.ai
  baseurl_source: declared
  description: The marketing-wizard API from Pomo — 5 operation(s) for marketing-wizard.
  name: Pomo Marketing Wizard API
  phrasing_intents:
  - id: generate_product_description_page_api_marketing_wizard_product_offerings__product_offering_id__generate_pdp_post
    intent: Generate a product description page
    question: How do I generate a product description page for a product offering?
  - id: list_product_description_pages_api_marketing_wizard_product_offerings__product_offering_id__pdps_get
    intent: List generated product description pages
    question: Which product description pages have already been generated for an offering?
  - id: get_product_description_page_detail_api_marketing_wizard_product_offerings__product_offering_id__pdps__pdp_id__get
    intent: Preview a generated product description page
    question: Can I preview a product description page I generated earlier?
  - id: download_product_description_page_html_api_marketing_wizard_product_offerings__product_offering_id__pdps__pdp_id__download_get
    intent: Download a product description page as HTML
    question: How do I download a product description page as a self-contained HTML file?
  - id: get_product_intelligence_api_marketing_wizard_intelligence_product__product_id__get
    intent: Get market intelligence for a product
    question: What market intelligence is available for a product?
  phrasing_ops: 5
  slug: pomo-marketing-wizard-api
- baseURL: https://api.usepomo.ai
  baseurl_source: declared
  description: The mcp API from Pomo — 7 operation(s) for mcp.
  name: Pomo MCP API
  phrasing_intents:
  - id: read_resource_api_mcp_resources_read_post
    intent: Read an MCP resource by ID
    question: How do I fetch one company profile or other resource by its ID?
  - id: list_resources_api_mcp_resources_list_post
    intent: List MCP resources of a type
    question: Which company profiles are available in my organization?
  - id: execute_tool_api_mcp_tools_execute_post
    intent: Run an MCP tool
    question: How do I generate campaign ideas with an MCP tool?
  - id: list_tools_api_mcp_tools_list_get
    intent: List MCP tools
    question: What tools does MCP support for function calling?
  - id: list_prompt_templates_api_mcp_prompts_list_get
    intent: List prompt templates
    question: What prompt templates are available for analytics or planning?
  - id: get_prompt_template_api_mcp_prompts__prompt_name__get
    intent: Get a prompt template
    question: What variables does a specific prompt template expect?
  - id: get_capabilities_api_mcp_capabilities_get
    intent: Get MCP capabilities
    question: What resources, tools and features does MCP support?
  phrasing_ops: 7
  slug: pomo-mcp-api
- baseURL: https://api.usepomo.ai
  baseurl_source: declared
  description: The meta_feed_campaigns API from Pomo — 7 operation(s) for meta_feed_campaigns.
  name: Pomo Meta Feed Campaigns API
  phrasing_intents:
  - id: get_meta_feed_campaigns_api_campaigns_online_ads_meta_feed_campaigns_get
    intent: List Meta Feed campaigns
    question: Which Meta Feed campaigns are running?
  - id: get_meta_feed_campaign_api_campaigns_online_ads_meta_feed_campaign__campaign_id__get
    intent: Get a Meta Feed campaign
    question: What are the settings of one Meta Feed campaign?
  - id: create_meta_feed_campaign_api_campaigns_online_ads_meta_feed_create_campaign_post
    intent: Create a Meta Feed campaign
    question: How do I create a Meta Feed campaign from a product description?
  - id: update_meta_feed_campaign_api_campaigns_online_ads_meta_feed_update_campaign_put
    intent: Update a Meta Feed campaign
    question: Can I change the headline or budget of a Meta Feed campaign?
  - id: edit_meta_feed_image_api_campaigns_online_ads_meta_feed_edit_image_post
    intent: Edit a Meta Feed image
    question: Can I edit the caption or alt text of a Meta Feed image?
  - id: upload_meta_feed_image_api_campaigns_online_ads_meta_feed_upload_image_post
    intent: Upload a Meta Feed image
    question: How do I upload an image for a Meta Feed campaign?
  - id: launch_meta_feed_campaign_api_campaigns_online_ads_meta_feed_launch_post
    intent: Launch a Meta Feed campaign
    question: How do I start a Meta Feed campaign?
  phrasing_ops: 7
  slug: pomo-meta-feed-campaigns-api
- baseURL: https://api.usepomo.ai
  baseurl_source: declared
  description: The meta_stories_reels_campaigns API from Pomo — 5 operation(s) for meta_stories_reels_campaigns.
  name: Pomo Meta Stories Reels Campaigns API
  phrasing_intents:
  - id: get_meta_stories_reels_campaigns_api_campaigns_online_ads_meta_stories_reels_campaigns_get
    intent: List Meta Stories and Reels campaigns
    question: Which Meta Stories and Reels campaigns have I created?
  - id: get_meta_stories_reels_campaign_api_campaigns_online_ads_meta_stories_reels_campaign__campaign_id__get
    intent: Get a Meta Stories Reels campaign
    question: How do I see the details of one Meta Stories Reels campaign?
  - id: create_meta_stories_reels_campaign_api_campaigns_online_ads_meta_stories_reels_create_campaign_post
    intent: Create a Meta Stories Reels campaign
    question: How do I create a Meta Stories Reels campaign from a product description?
  - id: update_meta_stories_reels_campaign_api_campaigns_online_ads_meta_stories_reels_update_campaign_put
    intent: Update a Meta Stories Reels campaign
    question: How do I change the headline or budget of a Meta Stories Reels campaign?
  - id: launch_meta_stories_reels_campaign_api_campaigns_online_ads_meta_stories_reels_launch_post
    intent: Launch a Meta Stories Reels campaign
    question: How do I launch a Meta Stories Reels campaign I've built?
  phrasing_ops: 5
  slug: pomo-meta-stories-reels-campaigns-api
- baseURL: https://api.usepomo.ai
  baseurl_source: declared
  description: The metrics API from Pomo — 1 operation(s) for metrics.
  name: Pomo Metrics API
  phrasing_intents:
  - id: get_metrics_metrics_get
    intent: Get Prometheus metrics
    question: Where can I read the application metrics in Prometheus text format?
  phrasing_ops: 1
  slug: pomo-metrics-api
- baseURL: https://api.usepomo.ai
  baseurl_source: declared
  description: The notifications API from Pomo — 7 operation(s) for notifications.
  name: Pomo Notifications API
  phrasing_intents:
  - id: get_organization_notifications_api_notifications_organization_inbox_get
    intent: Read my organization's notifications inbox
    question: What notifications has my organization received?
  - id: get_notifications_api_notifications_company_profile__company_profile_id__get
    intent: Read a company profile's notifications
    question: What notifications are waiting for a company profile?
  - id: apply_notification_action_api_notifications__notification_id__action_post
    intent: Accept or decline a notification
    question: How do I accept or decline a notification?
  - id: mark_notification_read_api_notifications__notification_id__read_post
    intent: Mark a notification as read
    question: How do I mark a single notification as read?
  - id: mark_all_notifications_read_api_notifications_company_profile__company_profile_id__mark_all_read_post
    intent: Mark all company notifications read
    question: How do I mark every notification for a company profile as read?
  - id: get_unread_count_api_notifications_company_profile__company_profile_id__unread_count_get
    intent: Count unread company notifications
    question: How many notifications are unread for a company profile?
  - id: get_notification_stats_api_notifications_company_profile__company_profile_id__stats_get
    intent: Get notification delivery stats
    question: How many notifications has a company profile received over the last few days?
  phrasing_ops: 7
  slug: pomo-notifications-api
- baseURL: https://api.usepomo.ai
  baseurl_source: declared
  description: The Online Ad Campaigns API from Pomo — 53 operation(s) for online ad campaigns.
  name: Pomo Online Ad Campaigns API
  phrasing_intents:
  - id: create_google_display_campaign_api_campaigns_online_ads_google_display_create_post
    intent: Create a Google Display ad campaign
    question: How do I run display ads on Google for my product?
  - id: create_google_search_campaign_api_campaigns_online_ads_google_search_create_post
    intent: Create a Google Search ad campaign
    question: How do I create a Google Search ad campaign?
  - id: create_meta_feed_campaign_api_campaigns_online_ads_meta_feed_create_post
    intent: Create a Meta Feed ad campaign
    question: How do I create a Meta Feed ad campaign?
  - id: create_meta_stories_reels_campaign_api_campaigns_online_ads_meta_stories_reels_create_post
    intent: Create a Meta Stories & Reels ad campaign
    question: How do I create a Meta Stories & Reels ad campaign?
  - id: create_amazon_sponsored_products_campaign_api_campaigns_online_ads_amazon_sponsored_products_create_post
    intent: Create an Amazon Sponsored Products campaign
    question: How do I create an Amazon Sponsored Products ad campaign?
  - id: create_amazon_sponsored_brands_campaign_api_campaigns_online_ads_amazon_sponsored_brands_create_post
    intent: Create an Amazon Sponsored Brands campaign
    question: How do I create an Amazon Sponsored Brands ad campaign?
  - id: create_amazon_sponsored_display_campaign_api_campaigns_online_ads_amazon_sponsored_display_create_post
    intent: Create an Amazon Sponsored Display campaign
    question: How do I create an Amazon Sponsored Display ad campaign?
  - id: create_tiktok_campaign_api_campaigns_online_ads_tiktok_create_post
    intent: Create a TikTok ad campaign
    question: How do I create a TikTok ad campaign?
  phrasing_ops: 55
  slug: pomo-online-ad-campaigns-api
- baseURL: https://api.usepomo.ai
  baseurl_source: declared
  description: The organization API from Pomo — 19 operation(s) for organization.
  name: Pomo Organization API
  phrasing_intents:
  - id: download_organization_data_api_v1_organization_data_download_get
    intent: Download an admin export bundle
    question: Can an admin download a restricted export bundle of the organization?
  - id: get_organization_api_v1_organization_get
    intent: Get the organization and its members
    question: Who are the members of my organization and what roles do they hold?
  - id: get_organization_billing_metadata_api_v1_organization_billing_metadata_get
    intent: Get billing metadata for recovery
    question: What billing metadata does the recovery surface need?
  - id: list_user_organizations_api_v1_organization_list_get
    intent: List organizations a user belongs to
    question: Which organizations does the current user belong to?
  - id: list_organization_invites_api_v1_organization_invites_get
    intent: List pending organization invites
    question: Which organization invites are still pending?
  - id: create_organization_invites_api_v1_organization_invites_post
    intent: Invite members by email
    question: How do I invite new people to my organization by email?
  - id: get_invite_domain_settings_endpoint_api_v1_organization_invite_domain_settings_get
    intent: Get allowed invite domains
    question: Which email domains are allowed to invite people to my organization?
  - id: update_invite_domain_settings_endpoint_api_v1_organization_invite_domain_settings_put
    intent: Allow or block invite domains
    question: How do I restrict organization invites to certain email domains?
  phrasing_ops: 22
  slug: pomo-organization-api
- baseURL: https://api.usepomo.ai
  baseurl_source: declared
  description: The overview API from Pomo — 1 operation(s) for overview.
  name: Pomo Overview API
  phrasing_intents:
  - id: get_overview_bootstrap_api_overview_bootstrap_get
    intent: Load the overview page's primary data
    question: What does the overview page need to render its primary data?
  phrasing_ops: 1
  slug: pomo-overview-api
- baseURL: https://api.usepomo.ai
  baseurl_source: declared
  description: The payment API from Pomo — 21 operation(s) for payment.
  name: Pomo Payment API
  phrasing_intents:
  - id: resume_subscription_api_payment_subscription_resume_post
    intent: Resume a subscription scheduled to cancel
    question: How do I keep a subscription that was set to cancel at the end of the period?
  - id: end_trial_and_start_paid_billing_api_payment_subscription_end_trial_post
    intent: End a free trial and start paid billing
    question: How do I switch a free trial to paid billing immediately?
  - id: get_subscription_payment_status_api_payment_subscription__subscription_id__payment_status_get
    intent: Check a subscription's payment status
    question: Has the latest invoice on my subscription paid?
  - id: subscription_debug_api_payment_subscription_debug_get
    intent: Check Stripe subscription configuration
    question: Is Stripe configured correctly for subscriptions on my account?
  - id: subscription_client_config_api_payment_subscription_client_config_get
    intent: Get client config for Stripe Elements
    question: What publishable key does the browser need to initialize Stripe Elements?
  - id: get_subscription_plans_api_payment_subscription_plans_get
    intent: List subscription plans
    question: What subscription plans are available?
  - id: init_payment_element_api_payment_subscription_init_payment_element_post
    intent: Start a client-first subscription payment
    question: How do I collect a card and billing address on the client before creating a subscription?
  - id: create_subscription_api_payment_subscription_subscribe_post
    intent: Subscribe an organization to a plan
    question: How do I subscribe a customer to the silver, gold or platinum plan?
  phrasing_ops: 21
  slug: pomo-payment-api
- baseURL: https://api.usepomo.ai
  baseurl_source: declared
  description: The pricing API from Pomo — 1 operation(s) for pricing.
  name: Pomo Pricing API
  phrasing_intents:
  - id: get_pricing_context_api_payment_pricing_context_get
    intent: Get the pricing context for a country
    question: What plan prices and intervals are available in a given country?
  phrasing_ops: 1
  slug: pomo-pricing-api
- baseURL: https://api.usepomo.ai
  baseurl_source: declared
  description: The Product Brainstorm API from Pomo — 4 operation(s) for product brainstorm.
  name: Pomo Product Brainstorm API
  phrasing_intents:
  - id: brainstorm_product_ideas_api_ai_product_lab_product_brainstorm_brainstorm_post
    intent: Brainstorm product ideas from a prompt
    question: How do I generate product ideas from a company context or prompt?
  - id: get_brainstorm_sessions_api_ai_product_lab_product_brainstorm_sessions_get
    intent: List brainstorm sessions
    question: What brainstorming sessions have I run?
  - id: get_brainstorm_session_api_ai_product_lab_product_brainstorm_sessions__session_id__get
    intent: Get one brainstorm session
    question: What ideas were generated in a specific brainstorm session?
  - id: delete_brainstorm_session_api_ai_product_lab_product_brainstorm_sessions__session_id__delete
    intent: Delete a brainstorm session
    question: How do I delete a brainstorm session I no longer need?
  - id: get_sessions_by_offering_api_ai_product_lab_product_brainstorm_sessions_by_offering__offering_id__get
    intent: List brainstorm sessions for an offering
    question: Which brainstorm sessions were run for one product offering?
  phrasing_ops: 5
  slug: pomo-product-brainstorm-api
- baseURL: https://api.usepomo.ai
  baseurl_source: declared
  description: The Product Brainstorm Test API from Pomo — 5 operation(s) for product brainstorm test.
  name: Pomo Product Brainstorm Test API
  phrasing_intents:
  - id: test_product_launch_api_ai_product_lab_product_brainstorm_test_post
    intent: Start an AI product launch test
    question: How do I test a product idea with AI personas?
  - id: get_test_results_api_ai_product_lab_product_brainstorm_test__test_id__get
    intent: Get a product launch test summary
    question: What were the overall results of a product launch test?
  - id: get_test_persona_responses_api_ai_product_lab_product_brainstorm_test__test_id__responses_get
    intent: Get persona responses to a product test
    question: What did the AI personas say about a product idea?
  - id: get_all_tests_api_ai_product_lab_product_brainstorm_tests_get
    intent: List product launch tests
    question: Which product launch tests has my company run?
  - id: get_test_heatmaps_api_ai_product_lab_product_brainstorm_test__test_id__heatmaps_get
    intent: Get heatmap data for a product test
    question: Where did users click most in a product test?
  phrasing_ops: 5
  slug: pomo-product-brainstorm-test-api
- baseURL: https://api.usepomo.ai
  baseurl_source: declared
  description: The product-offerings API from Pomo — 21 operation(s) for product-offerings.
  name: Pomo Product Offerings API
  phrasing_intents:
  - id: save_target_audiences_api_product_offerings_audiences_save_post
    intent: Save edited target audiences
    question: How do I persist the latest edited target audiences for a product offering?
  - id: get_product_offering_statuses_api_product_offerings_status_get
    intent: Poll statuses of active offerings
    question: Which product offerings are active right now?
  - id: get_single_product_offering_status_api_product_offerings__offering_id__status_get
    intent: Get one offering's status
    question: What is the status of a single product offering?
  - id: get_company_offering_details_api_product_offerings_company_details_get
    intent: Get the company-wide offering view
    question: What does the company-wide offering view look like?
  - id: get_product_offering_details_api_product_offerings__offering_id__details_get
    intent: Get a rich offering detail view
    question: What strategy and intelligence does a product offering have?
  - id: preview_product_refresh_api_product_offerings__product_offering_id__refresh_preview_post
    intent: Preview a product refresh
    question: Can I queue a preview of a product refresh without applying it?
  - id: apply_product_refresh_route_api_product_offerings__product_offering_id__refresh_apply_post
    intent: Apply a product refresh
    question: How do I persist the changes from a product refresh preview?
  - id: get_product_offerings_summary_api_product_offerings_summary_get
    intent: Get lightweight offering summary data
    question: What lightweight data is available for the offering list or grid?
  phrasing_ops: 22
  slug: pomo-product-offerings-api
- baseURL: https://api.usepomo.ai
  baseurl_source: declared
  description: The profile-content-editor API from Pomo — 3 operation(s) for profile-content-editor.
  name: Pomo Profile Content Editor API
  phrasing_intents:
  - id: preview_profile_content_edits_api_product_offerings_content_edit_preview_post
    intent: Preview profile content edits
    question: Can I see a before-and-after of the profile edits I'm about to make?
  - id: preview_profile_content_edits_from_documents_api_product_offerings_content_edit_document_preview_post
    intent: Edit profile content from Knowledge Base docs
    question: Can I generate edit proposals from uploaded Knowledge Base documents?
  - id: apply_profile_content_edit_route_api_product_offerings_content_edit_apply_post
    intent: Apply profile content edits
    question: How do I push the approved profile content edits live?
  phrasing_ops: 3
  slug: pomo-profile-content-editor-api
- baseURL: https://api.usepomo.ai
  baseurl_source: declared
  description: The programmatic API from Pomo — 3 operation(s) for programmatic.
  name: Pomo Programmatic API
  phrasing_intents:
  - id: hello_api_programmatic_v1_hello_get
    intent: Say hello to the programmatic API
    question: Is there a test endpoint to confirm my programmatic API connection?
  - id: generate_campaign_ideas_api_programmatic_v1_campaign_ideas_post
    intent: Generate social media campaign ideas
    question: How do I generate social media campaign ideas from a goal and audience?
  - id: generate_campaigns_from_ideas_api_programmatic_v1_campaign_ideas_generate_post
    intent: Generate campaigns from a list of ideas
    question: How do I turn a list of campaign ideas into full campaigns?
  phrasing_ops: 3
  slug: pomo-programmatic-api
- baseURL: https://api.usepomo.ai
  baseurl_source: declared
  description: The programmatic-keys API from Pomo — 3 operation(s) for programmatic-keys.
  name: Pomo Programmatic Keys API
  phrasing_intents:
  - id: list_api_keys_api_programmatic_keys_get
    intent: List programmatic API keys
    question: Which programmatic API keys have I created?
  - id: create_api_key_for_profile_api_programmatic_keys_post
    intent: Create a programmatic API key
    question: How do I generate a programmatic API key for my profile?
  - id: revoke_api_key_api_programmatic_keys__api_key_id__revoke_post
    intent: Revoke a programmatic API key
    question: How do I revoke a programmatic API key?
  - id: list_api_key_usage_api_programmatic_keys__api_key_id__usage_get
    intent: List a programmatic key's usage
    question: Which requests has a given programmatic key been used for?
  phrasing_ops: 4
  slug: pomo-programmatic-keys-api
- baseURL: https://api.usepomo.ai
  baseurl_source: declared
  description: The quickbooks API from Pomo — 7 operation(s) for quickbooks.
  name: Pomo Quickbooks API
  phrasing_intents:
  - id: get_quickbooks_review_queue_api_quickbooks_review_queue_get
    intent: Review flagged QuickBooks expenses
    question: Which marketing expenses are missing a category or have low model confidence?
  - id: list_quickbooks_mappings_api_quickbooks_mappings_get
    intent: List QuickBooks expense mappings
    question: What vendor and account mappings exist for QuickBooks expense classification?
  - id: create_quickbooks_mapping_api_quickbooks_mappings_post
    intent: Add a QuickBooks expense mapping
    question: How do I map a new vendor name to a QuickBooks account?
  - id: update_quickbooks_mapping_api_quickbooks_mappings__mapping_id__patch
    intent: Update a QuickBooks expense mapping
    question: How do I change the account a vendor mapping points to?
  - id: delete_quickbooks_mapping_api_quickbooks_mappings__mapping_id__delete
    intent: Delete a QuickBooks expense mapping
    question: How do I remove a vendor mapping I no longer use?
  - id: get_quickbooks_expense_splits_api_quickbooks_expenses__qb_token__splits_get
    intent: Get splits of a QuickBooks expense
    question: How are the amounts split across accounts on a QuickBooks expense?
  - id: upsert_quickbooks_expense_splits_api_quickbooks_expenses__qb_token__splits_put
    intent: Set splits on a QuickBooks expense
    question: How do I assign amounts to accounts on a QuickBooks expense?
  - id: annotate_quickbooks_expense_api_quickbooks_expenses__qb_token__patch
    intent: Mark a QuickBooks expense as marketing
    question: How do I tell Pomo this QuickBooks transaction is marketing spend?
  phrasing_ops: 10
  slug: pomo-quickbooks-api
- baseURL: https://api.usepomo.ai
  baseurl_source: declared
  description: The Robots.txt API from Pomo — 1 operation(s) for robots.txt.
  name: Pomo Robots.txt API
  phrasing_intents:
  - id: robots_txt_robots_txt_get
    intent: Serve a robots.txt file
    question: How do I get the robots.txt file for my site?
  phrasing_ops: 1
  slug: pomo-robots-txt-api
- baseURL: https://api.usepomo.ai
  baseurl_source: declared
  description: The SEO Analysis API from Pomo — 14 operation(s) for seo analysis.
  name: Pomo SEO Analysis API
  phrasing_intents:
  - id: create_seo_analysis_api_seo_analyze_post
    intent: Start an SEO analysis for a website
    question: How do I kick off a full SEO analysis for my company's website?
  - id: get_seo_analysis_api_seo_analysis__analysis_id__get
    intent: Get an SEO analysis
    question: What are the overall SEO scores for an analysis?
  - id: get_score_breakdown_api_seo_analysis__analysis_id__score_breakdown__category__get
    intent: Break down an SEO score
    question: How was a particular SEO score calculated?
  - id: list_seo_analyses_api_seo_company__company_profile_id__analyses_get
    intent: List SEO analyses for a company
    question: What SEO analyses have been run for a company?
  - id: get_seo_recommendations_api_seo_analysis__analysis_id__recommendations_get
    intent: Get SEO recommendations
    question: What SEO recommendations does an analysis suggest?
  - id: dismiss_recommendation_api_seo_recommendation__rec_id__dismiss_put
    intent: Dismiss an SEO recommendation
    question: How do I mark an SEO recommendation as dismissed?
  - id: complete_recommendation_api_seo_recommendation__rec_id__complete_put
    intent: Mark an SEO recommendation as completed
    question: How do I record that I've fixed an SEO issue?
  - id: get_analysis_pages_api_seo_analysis__analysis_id__pages_get
    intent: Get per-page SEO results
    question: What SEO issues were found on each page?
  phrasing_ops: 14
  slug: pomo-seo-analysis-api
- baseURL: https://api.usepomo.ai
  baseurl_source: declared
  description: The Sitemap.xml API from Pomo — 1 operation(s) for sitemap.xml.
  name: Pomo Sitemap.xml API
  phrasing_intents:
  - id: sitemap_xml_sitemap_xml_get
    intent: Get the search engine sitemap
    question: Where is the sitemap.xml file for search engines?
  phrasing_ops: 1
  slug: pomo-sitemap-xml-api
- baseURL: https://api.usepomo.ai
  baseurl_source: declared
  description: The social-platform API from Pomo — 4 operation(s) for social-platform.
  name: Pomo Social Platform API
  phrasing_intents:
  - id: x_auth_api_external_platform_x_social_auth_get
    intent: Start X (Twitter) OAuth
    question: How do I connect my X account to post social posts?
  - id: x_callback_api_external_platform_x_social_callback_get
    intent: Complete the X OAuth callback
    question: What happens after I approve the X connection?
  - id: get_x_status_api_external_platform_x_social_status_get
    intent: Check the X connection status
    question: Is my X account still connected?
  - id: disconnect_x_api_external_platform_x_social_disconnect_post
    intent: Disconnect the X integration
    question: How do I disconnect my X account?
  phrasing_ops: 4
  slug: pomo-social-platform-api
- baseURL: https://api.usepomo.ai
  baseurl_source: declared
  description: The Social Post Campaigns API from Pomo — 21 operation(s) for social post campaigns.
  name: Pomo Social Post Campaigns API
  phrasing_intents:
  - id: edit_social_post_content_api_campaigns_social_post_edit_content_post
    intent: Edit social post content with an AI prompt
    question: How do I rewrite a social post's caption and hashtags with an edit prompt?
  - id: direct_edit_social_post_api_campaigns_social_post_direct_edit_social_post_post
    intent: Directly edit a social post's text
    question: Can I overwrite a social post's caption and hashtags by hand?
  - id: delete_social_post_api_campaigns_social_post_delete_social_post_delete
    intent: Delete a social media post
    question: How do I delete a social media post I created?
  - id: edit_social_post_image_api_campaigns_social_post_edit_social_post_image_post
    intent: Edit a social post image with an AI prompt
    question: Can I change a social post's image with an edit prompt?
  - id: upload_social_post_image_api_campaigns_social_post_upload_social_post_image_post
    intent: Upload an image for a social post
    question: How do I upload a new image for a social post?
  - id: fetch_all_social_post_campaigns_api_campaigns_social_post_social_post_campaigns_get
    intent: List social post campaigns
    question: Which social post campaigns have I created?
  - id: delete_social_post_campaign_api_campaigns_social_post_social_post_campaign__campaign_id__delete
    intent: Delete a social post campaign
    question: How do I delete an entire social post campaign?
  - id: delete_social_post_campaign_idea_api_campaigns_social_post_social_post_campaign__campaign_id__idea__idea_number__delete
    intent: Delete one idea from a social post campaign
    question: Can I delete just one idea from a social post campaign?
  phrasing_ops: 21
  slug: pomo-social-post-campaigns-api
- baseURL: https://api.usepomo.ai
  baseurl_source: declared
  description: The social-posts API from Pomo — 7 operation(s) for social-posts.
  name: Pomo Social Posts API
  phrasing_intents:
  - id: get_platforms_api_social_posts_platforms_get
    intent: List supported social platforms
    question: Which social media platforms can I generate posts for?
  - id: get_platform_post_types_api_social_posts_platforms__platform__post_types_get
    intent: List post types for a platform
    question: What post types does a given platform support?
  - id: generate_social_posts_api_social_posts_generate_post
    intent: Generate social posts for one platform
    question: How do I generate a social media post for one platform?
  - id: batch_generate_posts_api_social_posts_batch_generate_post
    intent: Generate posts for many platforms at once
    question: Can I generate posts for several platforms in one request?
  - id: get_campaigns_api_social_posts_campaigns_get
    intent: List social media campaigns
    question: Which social media campaigns have I created?
  - id: get_campaign_details_api_social_posts_campaigns__campaign_id__get
    intent: Get a social media campaign
    question: What are the details of one social media campaign?
  - id: update_campaign_api_social_posts_campaigns__campaign_id__put
    intent: Update a social media campaign
    question: Can I change the caption or hashtags of a social media campaign?
  - id: delete_campaign_api_social_posts_campaigns__campaign_id__delete
    intent: Delete a social media campaign
    question: Can I delete a social media campaign and all its variations?
  phrasing_ops: 9
  slug: pomo-social-posts-api
- baseURL: https://api.usepomo.ai
  baseurl_source: declared
  description: The Test Logging API from Pomo — 1 operation(s) for test logging.
  name: Pomo Test Logging API
  phrasing_intents:
  - id: test_logging_test_logging_get
    intent: Check that request ID logging works
    question: Is my request ID being logged correctly?
  phrasing_ops: 1
  slug: pomo-test-logging-api
- baseURL: https://api.usepomo.ai
  baseurl_source: declared
  description: The TikTok Video Ads API from Pomo — 6 operation(s) for tiktok video ads.
  name: Pomo TikTok Video Ads API
  phrasing_intents:
  - id: create_tiktok_video_ad_campaign_api_campaigns_online_ads_tiktok_video_post
    intent: Create a TikTok video ad campaign
    question: How do I launch a new TikTok video ad campaign?
  - id: get_tiktok_video_campaigns_api_campaigns_online_ads_tiktok_video_get
    intent: List TikTok video ad campaigns
    question: Which TikTok video ad campaigns are running on my account?
  - id: get_tiktok_video_ad_campaigns_api_campaigns_online_ads_tiktok_video_all_get
    intent: List all TikTok video ad campaigns
    question: What TikTok video campaigns exist across my whole account?
  - id: get_tiktok_video_call_to_actions_api_campaigns_online_ads_tiktok_video_call_to_actions_get
    intent: List TikTok video ad call-to-action options
    question: What call-to-action options can I use in TikTok video ads?
  - id: get_tiktok_video_ad_campaign_api_campaigns_online_ads_tiktok_video__campaign_id__get
    intent: Get a TikTok video ad campaign
    question: How do I view the details of one TikTok video ad campaign?
  - id: delete_tiktok_video_ad_campaign_api_campaigns_online_ads_tiktok_video_campaign__campaign_id__delete
    intent: Delete a TikTok video ad campaign
    question: How do I delete a TikTok video ad campaign?
  - id: update_tiktok_video_ad_campaign_api_campaigns_online_ads_tiktok_video_update_campaign_put
    intent: Update a TikTok video ad campaign
    question: How do I change the headline or budget of an existing TikTok video ad campaign?
  phrasing_ops: 7
  slug: pomo-tiktok-video-ads-api
- baseURL: https://api.usepomo.ai
  baseurl_source: declared
  description: The udm API from Pomo — 45 operation(s) for udm.
  name: Pomo Udm API
  phrasing_intents:
  - id: get_revenue_daily_api_udm_revenue_daily_get
    intent: Break down daily revenue by channel
    question: How much revenue came in from each channel each day?
  - id: get_revenue_summary_api_udm_revenue_summary_get
    intent: Summarize revenue for a date range
    question: What are my total revenue and gross profit for a period?
  - id: get_ad_performance_api_udm_ads_performance_get
    intent: Get daily ad performance by platform
    question: How are my ads performing each day on each platform?
  - id: get_blended_roas_api_udm_ads_roas_get
    intent: Get blended ROAS across platforms
    question: What is my overall return on ad spend across all platforms?
  - id: get_top_customers_api_udm_customers_top_get
    intent: List top customers by LTV or orders
    question: Who are my top customers by lifetime value?
  - id: get_customer_quality_segments_api_udm_customers_quality_segments_get
    intent: Segment customers by quality
    question: Which customers are high-LTV, repeat, one-time, discount-heavy or lapsed?
  - id: get_acquisition_source_quality_api_udm_customers_acquisition_quality_get
    intent: Group customers by first acquisition source
    question: How do customers acquired through different UTM campaigns compare?
  - id: get_discount_buyer_quality_api_udm_customers_discount_quality_get
    intent: Compare repeat and LTV of full-price vs discount buyers
    question: How do full-price buyers compare to discount-exposed and discount-heavy buyers in lifetime value?
  phrasing_ops: 45
  slug: pomo-udm-api
- baseURL: https://api.usepomo.ai
  baseurl_source: declared
  description: The Unified Data Model API from Pomo — 45 operation(s) for unified data model.
  name: Pomo Unified Data Model API
  phrasing_intents:
  - id: get_revenue_daily_api_udm_revenue_daily_get
    intent: Break down daily revenue by channel
    question: Which channels drove the most revenue each day?
  - id: get_revenue_summary_api_udm_revenue_summary_get
    intent: Summarize revenue for a date range
    question: What are my total revenue and profit for last month?
  - id: get_ad_performance_api_udm_ads_performance_get
    intent: Get daily ad performance by platform
    question: How are my ads performing day by day?
  - id: get_blended_roas_api_udm_ads_roas_get
    intent: Get blended ROAS across platforms
    question: What is my overall return on ad spend across all platforms?
  - id: get_top_customers_api_udm_customers_top_get
    intent: List top customers by LTV or orders
    question: Who are my highest-LTV customers?
  - id: get_customer_quality_segments_api_udm_customers_quality_segments_get
    intent: Segment customers by quality
    question: Which customers are high-LTV, repeat, one-time, discount-heavy or at-risk?
  - id: get_acquisition_source_quality_api_udm_customers_acquisition_quality_get
    intent: Score customer quality by acquisition source
    question: Which first-touch UTM campaigns bring the highest-quality customers?
  - id: get_discount_buyer_quality_api_udm_customers_discount_quality_get
    intent: Get quality scores for discount buyers
    question: How do I split repeat purchase outcomes by buyer type?
  phrasing_ops: 45
  slug: pomo-unified-data-model-api
- baseURL: https://api.usepomo.ai
  baseurl_source: declared
  description: The url-shortener API from Pomo — 2 operation(s) for url-shortener.
  name: Pomo URL Shortener API
  phrasing_intents:
  - id: create_shortened_url_api_url_shortener_shorten__post
    intent: Shorten a long URL
    question: How do I shorten a long link so it's easier to share?
  - id: redirect_to_long_url_api_url_shortener_s__short_code__get
    intent: Open a shortened URL
    question: What happens when someone clicks a shortened link?
  phrasing_ops: 2
  slug: pomo-url-shortener-api
- baseURL: https://api.usepomo.ai
  baseurl_source: declared
  description: The usage API from Pomo — 2 operation(s) for usage.
  name: Pomo Usage API
  phrasing_intents:
  - id: get_usage_stats_api_payment_usage_usage_stats_get
    intent: Get my usage counts and limits
    question: How many tokens have I used this billing period, and what is my limit?
  - id: get_usage_percentage_api_payment_usage_usage_percentage_get
    intent: Get my overall usage percentage
    question: What percentage of my usage limit have I reached?
  phrasing_ops: 2
  slug: pomo-usage-api
- baseURL: https://api.usepomo.ai
  baseurl_source: declared
  description: The user-activity API from Pomo — 4 operation(s) for user-activity.
  name: Pomo User Activity API
  phrasing_intents:
  - id: record_product_events_api_activity_events_post
    intent: Record product events for a session
    question: How do I log product events from a user's session?
  - id: record_presence_ping_api_activity_ping_post
    intent: Record a presence ping for a session
    question: How do I send a presence ping for a user's session?
  - id: list_presence_api_activity_presence_get
    intent: List presence pings for an organization
    question: Who is currently active in my organization?
  - id: get_user_activity_timeline_api_activity_users__user_id__timeline_get
    intent: Get a user's activity timeline
    question: What has a specific user been doing in the product?
  phrasing_ops: 4
  slug: pomo-user-activity-api
- baseURL: https://api.usepomo.ai
  baseurl_source: declared
  description: The user-preferences API from Pomo — 3 operation(s) for user-preferences.
  name: Pomo User Preferences API
  phrasing_intents:
  - id: get_user_preferences_api_preferences_get
    intent: Get my user preferences
    question: What preferences are saved for my account?
  - id: update_user_preferences_api_preferences_put
    intent: Update my user preferences
    question: How do I change my theme or tutorial status?
  - id: reset_user_preferences_api_preferences_delete
    intent: Reset my user preferences
    question: Can I clear all my saved preferences?
  - id: get_user_preferences_config_api_preferences_config_get
    intent: Get the preferences config
    question: What preference keys does the app support?
  - id: claim_release_announcement_api_preferences_release_announcements_claim_post
    intent: Claim a release announcement
    question: How do I mark a release spotlight as seen?
  phrasing_ops: 5
  slug: pomo-user-preferences-api
- baseURL: https://api.usepomo.ai
  baseurl_source: declared
  description: The users API from Pomo — 2 operation(s) for users.
  name: Pomo Users API
  phrasing_intents:
  - id: get_genai_usage_stats_api_users_analytics_genai_usage_get
    intent: Get my GenAI usage counts
    question: How many text and image generations have I used?
  - id: get_genai_usage_with_quota_api_users_analytics_genai_usage_with_quota_get
    intent: Get GenAI usage with quota labels
    question: How close am I to my GenAI quota?
  phrasing_ops: 2
  slug: pomo-users-api
artifact_total: 112
asyncapis:
- description: ''
  name: Pomo Event Surface
  slug: pomo-event-surface
common:
- group: other
  href: https://artifacts.apis.io/pomo/capabilities/pomo-capability-edges.yml
  title: Pomo Business Capability Map
  type: CapabilityMap
  url: capabilities/pomo-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/pomo/overlays/pomo-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/pomo-openapi-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/pomo/security/pomo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pomo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://usepomo.ai/
- group: agent
  href: https://artifacts.apis.io/pomo/llms/pomo-llms.txt
  title: Pomo llms.txt (AI discovery)
  type: LLMsTxt
  url: llms/pomo-llms.txt
- group: commercial
  href: https://artifacts.apis.io/pomo/plans/pomo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pomo-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/pomo/rate-limits/pomo-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pomo-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/pomo/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: company
  title: ''
  type: Blog
  url: https://usepomo.ai/blog
- group: operate
  title: Contact
  type: Support
  url: https://usepomo.ai/contact
- group: operate
  title: FAQ
  type: HelpCenter
  url: https://usepomo.ai/faq
- group: commercial
  title: Plans and pricing (homepage subscriptions section)
  type: Pricing
  url: https://usepomo.ai/
- group: start
  title: Sign up (route named in https://usepomo.ai/robots.txt)
  type: SignUp
  url: https://usepomo.ai/sign-up
- group: start
  title: Sign in (route named in https://usepomo.ai/robots.txt)
  type: Login
  url: https://usepomo.ai/sign-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://usepomo.ai/pages/terms-of-service.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://usepomo.ai/pages/privacy-policy.html
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/pomohq/
- group: commercial
  href: https://artifacts.apis.io/pomo/terms/pomo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/pomo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/pomo/privacy/pomo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pomo-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/pomo/eligibility/pomo-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/pomo-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/pomo/ai-preferences/pomo-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/pomo-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/pomo/data-license/pomo-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/pomo-data-license.yml
created: '2026-07-17'
description: Pomo is an AI marketing platform that runs an always-on AI marketing team, turning continuous market, competitor, brand, and trend intelligence into strategy, creative direction, ad-placement planning, and launch-ready campaign workflows for lean growth, brand, and performance teams. It monitors signals daily, surfaces opportunity and whitespace, drafts approval-ready campaigns, briefs, and creatives, and supports AEO/GEO AI-search visibility and Marketing Mix Modeling. Pomo is also offered as a managed service where in-house marketing experts operate the platform on a customer's behalf. The platform runs on a public FastAPI backend at api.usepomo.ai that publishes an OpenAPI 3.1 contract covering 924 paths and 994 operations across campaigns, competitor tracking, market intelligence, earned media, influencer discovery, a unified data model, and connectors to Meta, Google, TikTok, LinkedIn, Shopify, Square, Stripe, QuickBooks, Klaviyo, HubSpot, and Slack, plus a bearer-gated
  programmatic API with self-service API keys and an internal MCP tool broker. The legal entity is MachFlow, Inc. dba Pomo. Founded in 2025 and based in Palo Alto, California, Pomo raised a $4.5M seed round led by Kindred Ventures with Databricks Ventures, SV Angel, and angel investors.
finops:
- has_sources: true
  method: derived
  name: Pomo Finops
  primary_unit: subscription
  service_category: ''
  slug: pomo-finops
  template: false
image: https://usepomo.ai/assets/landing-page/cta-demo.png
layout: provider
modified: '2026-08-13'
name: Pomo
nav: Providers
network: true
overview: 'Pomo publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 100 APIs, including Ab Groups API, Agent Jobs API, Agentic Chat API, and 97 more. Tagged areas include Company, Marketing, Artificial Intelligence, Market Intelligence, and Competitive Intelligence.


  The Pomo catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Pomo''s developer surface includes engineering blog, support, pricing, signup flow, and 18 more developer resources.'
plans:
- name: Pomo Plans Pricing
  plan_count: 5
  slug: pomo-plans-pricing
- name: Pomo Price Estimates
  plan_count: 0
  slug: pomo-price-estimates
random_paper: 3
rate_limits:
- limit_count: 1
  name: Pomo Rate Limits
  slug: pomo-rate-limits
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Pomo API Rules
  rule_count: 47
  severity_counts:
    error: 27
    hint: 0
    info: 2
    warn: 18
  slug: pomo-rules
score:
  band: strong
  composite: 59.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.08
      facet: regulatory
      mean: 17.9
      score: 17.4
      weight: 0.15
    - against: peer mean
      contribution: 9.29
      facet: upsert
      mean: 7.06
      score: 100.0
      weight: 0.1
    base: 50.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.35
  coverage:
    artifact_dirs: 38
    catalog_earned: 64.5
    catalog_earned_first_party: 20.0
    catalog_gap: 50.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 18.2
    contract_quality: 53.2
    developer_ergonomics: 36.6
    discoverability: 73.2
    operational_transparency: 26.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 59.3
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 100
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 100.0
screenshot: https://apis.io/screenshots/pomo/pomo-2026-08-17T081321.png
security:
- kind: authentication
  name: Pomo Authentication
  slug: pomo-authentication
  summary_line: http/apiKey · 2 schemes
- kind: domain-security
  name: Pomo Domain Security
  slug: pomo-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 4
skills:
- name: pomo-agentic-jobs
  slug: pomo-agentic-jobs
  url: https://artifacts.apis.io/pomo/skills/pomo-agentic-jobs.md
- name: pomo-competitor-tracking
  slug: pomo-competitor-tracking
  url: https://artifacts.apis.io/pomo/skills/pomo-competitor-tracking.md
- name: pomo-market-intelligence
  slug: pomo-market-intelligence
  url: https://artifacts.apis.io/pomo/skills/pomo-market-intelligence.md
- name: pomo-programmatic-campaign-ideas
  slug: pomo-programmatic-campaign-ideas
  url: https://artifacts.apis.io/pomo/skills/pomo-programmatic-campaign-ideas.md
slug: pomo
tags:
- Company
- Marketing
- Artificial Intelligence
- Market Intelligence
- Competitive Intelligence
- Marketing Automation
- Generative AI
- Software-as-a-Service
- Answer Engine Optimization
- Advertising
- Social Media
- Influencer Marketing
- Campaign Management
website: https://usepomo.ai/
---
