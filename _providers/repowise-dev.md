---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 50.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 51
  human_in_the_loop: 0
  name: repowise-dev Agentic Access
  operation_count: 219
  slug: repowise-dev-agentic-access
  summary_line: 219 operations · 51 acting
api_count: 1
apis:
- baseURL: https://api.repowise.dev
  baseurl_source: declared
  description: The actions API from repowise-dev — 3 operation(s) for actions.
  name: repowise-dev Actions API
  phrasing_intents:
  - id: get_actions_api_repos__repo_id__actions_get
    intent: List a repo's actions
    question: What actions are open on my codebase?
  - id: get_action_prompt_api_repos__repo_id__actions__action_id__prompt_get
    intent: Get an action's harness prompt
    question: How do I write a harness prompt for an action?
  - id: put_action_state_api_repos__repo_id__actions__action_id__state_put
    intent: Answer or snooze an action
    question: How do I answer an action?
  phrasing_ops: 3
  slug: repowise-dev-actions-api
- baseURL: https://api.repowise.dev
  baseurl_source: declared
  description: The areas API from repowise-dev — 3 operation(s) for areas.
  name: repowise-dev Areas API
  phrasing_intents:
  - id: get_area_tree_api_repos__repo_id__areas_tree_get
    intent: Get the area tree for a repo
    question: What does the area tree look like for a codebase?
  - id: get_area_detail_api_repos__repo_id__areas__area_path__get
    intent: Get an area's detail card
    question: What are the worst files and hotspots in one area?
  - id: get_area_detail_api_repos__repo_id__areas_get
    intent: Get an area by path
    question: Can I fetch an area's detail by its path?
  phrasing_ops: 3
  slug: repowise-dev-areas-api
- baseURL: https://api.repowise.dev
  baseurl_source: declared
  description: The blast-radius API from repowise-dev — 1 operation(s) for blast-radius.
  name: repowise-dev Blast Radius API
  phrasing_intents:
  - id: analyze_blast_radius_api_repos__repo_id__blast_radius_post
    intent: Compute blast radius for a PR
    question: How much would a proposed PR break across my codebase?
  phrasing_ops: 1
  slug: repowise-dev-blast-radius-api
- baseURL: https://api.repowise.dev
  baseurl_source: declared
  description: The c4 API from repowise-dev — 7 operation(s) for c4.
  name: repowise-dev C4 API
  phrasing_intents:
  - id: get_c4_l1_api_graph__repo_id__c4_l1_get
    intent: Get the C4 Level 1 diagram
    question: What is the C4 Level 1 diagram for a repository?
  - id: get_c4_l2_api_graph__repo_id__c4_l2_get
    intent: Get the C4 Level 2 diagram
    question: What is the C4 Level 2 container diagram for a repository?
  - id: get_c4_l3_api_graph__repo_id__c4_l3_get
    intent: Get the C4 Level 3 diagram for a container
    question: What is the C4 Level 3 component diagram for one container?
  - id: get_c4_mermaid_api_graph__repo_id__c4_mermaid_get
    intent: Get C4 Mermaid source
    question: Can I export the C4 diagram as Mermaid source?
  - id: get_c4_structurizr_api_graph__repo_id__c4_structurizr_get
    intent: Get C4 Structurizr DSL
    question: Can I get the C4 model as Structurizr DSL?
  - id: get_architecture_view_api_graph__repo_id__architecture_view_get
    intent: Get the architecture view
    question: What does the architecture view of a repository look like?
  - id: get_zoom_map_api_graph__repo_id__zoom_map_get
    intent: Get the zoom map containment tree
    question: Can I get the continuous-zoom containment tree for a repository?
  phrasing_ops: 7
  slug: repowise-dev-c4-api
- baseURL: https://api.repowise.dev
  baseurl_source: declared
  description: The changes API from repowise-dev — 4 operation(s) for changes.
  name: repowise-dev Changes API
  phrasing_intents:
  - id: list_changes_api_repos__repo_id__changes_get
    intent: List changes to a repo
    question: Which changes in my repo improved or worsened code health?
  - id: changes_summary_api_repos__repo_id__changes_summary_get
    intent: Summarize changes to a repo
    question: How many changes in a period improved or worsened health?
  - id: get_change_api_repos__repo_id__changes__change_id__get
    intent: Get one change
    question: What did a specific change do to code health?
  - id: rank_suspects_api_repos__repo_id__suspects_post
    intent: Rank changes by symptom
    question: Which changes in a window rank highest against a symptom?
  phrasing_ops: 4
  slug: repowise-dev-changes-api
- baseURL: https://api.repowise.dev
  baseurl_source: declared
  description: The chat API from repowise-dev — 9 operation(s) for chat.
  name: repowise-dev Chat API
  phrasing_intents:
  - id: chat_messages_api_repos__repo_id__chat_messages_post
    intent: Chat with a codebase
    question: How do I ask a question about my codebase and stream the answer back?
  - id: chat_suggestions_api_repos__repo_id__chat_suggestions_get
    intent: Get suggested questions for a page
    question: What questions has this page earned for the chat?
  - id: open_chat_session_api_chat_sessions_post
    intent: Open or resume a chat session
    question: How do I open a chat session for a repo?
  - id: find_chat_sessions_api_chat_sessions_get
    intent: Find a chat session by external reference
    question: Which chat session does my external reference point to?
  - id: send_chat_session_message_api_chat_sessions__session_id__messages_post
    intent: Send a message to a chat session
    question: How do I send a message to an existing chat session?
  - id: list_conversations_api_repos__repo_id__chat_conversations_get
    intent: List chat conversations in a repo
    question: What chat conversations exist in my codebase?
  - id: get_conversation_api_repos__repo_id__chat_conversations__conversation_id__get
    intent: Get a chat conversation
    question: How do I read one chat conversation?
  - id: delete_conversation_api_repos__repo_id__chat_conversations__conversation_id__delete
    intent: Delete a chat conversation
    question: How do I delete a chat conversation?
  phrasing_ops: 13
  slug: repowise-dev-chat-api
- baseURL: https://api.repowise.dev
  baseurl_source: declared
  description: The claude-md API from repowise-dev — 2 operation(s) for claude-md.
  name: repowise-dev Claude Md API
  phrasing_intents:
  - id: get_claude_md_api_repos__repo_id__claude_md_get
    intent: Preview a repo's CLAUDE.md
    question: Can I see what Claude.md would look like without saving it?
  - id: generate_claude_md_api_repos__repo_id__claude_md_generate_post
    intent: Generate and write CLAUDE.md
    question: How do I regenerate CLAUDE.md and save it to the repo?
  phrasing_ops: 2
  slug: repowise-dev-claude-md-api
- baseURL: https://api.repowise.dev
  baseurl_source: declared
  description: The code-health API from repowise-dev — 24 operation(s) for code-health.
  name: repowise-dev Code Health API
  phrasing_intents:
  - id: health_badge_json_api_repos__repo_id__health_badge_json_get
    intent: Get a shields.io health badge
    question: Can I embed a code health score as a shields.io badge?
  - id: health_badge_svg_api_repos__repo_id__health_badge_svg_get
    intent: Get a self-rendered SVG health badge
    question: Is there an SVG health badge that renders without an external service?
  - id: churn_complexity_api_repos__repo_id__health_churn_complexity_get
    intent: Plot churn vs complexity per file
    question: Which files have high churn and high cyclomatic complexity?
  - id: health_coverage_api_repos__repo_id__health_coverage_get
    intent: Get coverage summary and per-file rows
    question: What is the test coverage across my repo?
  - id: health_tests_reaching_api_repos__repo_id__health_tests_reaching_get
    intent: See which tests reach a file
    question: Which tests reach a given file path in my repo?
  - id: health_coverage_patch_api_repos__repo_id__health_coverage_patch_get
    intent: Get patch coverage for a git range
    question: What would coverage look like for a git range?
  - id: list_health_files_api_repos__repo_id__health_files_get
    intent: List health files
    question: Which files have the lowest health scores?
  - id: file_score_breakdown_api_repos__repo_id__health_files_breakdown_get
    intent: Break down a file's health score
    question: Why does a particular file score so low?
  phrasing_ops: 24
  slug: repowise-dev-code-health-api
- baseURL: https://api.repowise.dev
  baseurl_source: declared
  description: The costs API from repowise-dev — 3 operation(s) for costs.
  name: repowise-dev Costs API
  phrasing_intents:
  - id: get_cost_summary_api_repos__repo_id__costs_summary_get
    intent: Get a repo's aggregate costs
    question: How much has a repository cost me in total?
  - id: list_costs_api_repos__repo_id__costs_get
    intent: Group a repo's costs
    question: Which models or operations cost the most in my repository?
  - id: get_savings_api_repos__repo_id__savings_get
    intent: Get a repo's achieved savings
    question: How much have my agents saved in this repository?
  phrasing_ops: 3
  slug: repowise-dev-costs-api
- baseURL: https://api.repowise.dev
  baseurl_source: declared
  description: The coupling API from repowise-dev — 2 operation(s) for coupling.
  name: repowise-dev Coupling API
  phrasing_intents:
  - id: coupling_api_repos__repo_id__coupling_get
    intent: Get a repo's change-coupling graph
    question: Which files in my repo change together most often?
  - id: coupling_areas_api_repos__repo_id__coupling_areas_get
    intent: Rank areas by how much they change together
    question: Which areas of my codebase change together most?
  phrasing_ops: 2
  slug: repowise-dev-coupling-api
- baseURL: https://api.repowise.dev
  baseurl_source: declared
  description: The dead-code API from repowise-dev — 4 operation(s) for dead-code.
  name: repowise-dev Dead Code API
  phrasing_intents:
  - id: list_dead_code_api_repos__repo_id__dead_code_get
    intent: List dead code findings in a repo
    question: Which dead code findings does Repowise have for my repository?
  - id: analyze_dead_code_api_repos__repo_id__dead_code_analyze_post
    intent: Trigger a fresh dead code analysis
    question: How do I kick off a new dead code scan for a repository?
  - id: dead_code_summary_api_repos__repo_id__dead_code_summary_get
    intent: Get dead code statistics for a repo
    question: How much dead code does my repository have?
  - id: resolve_finding_api_dead_code__finding_id__patch
    intent: Resolve a dead code finding
    question: How do I mark a dead code finding as resolved?
  phrasing_ops: 4
  slug: repowise-dev-dead-code-api
- baseURL: https://api.repowise.dev
  baseurl_source: declared
  description: The decisions API from repowise-dev — 10 operation(s) for decisions.
  name: repowise-dev Decisions API
  phrasing_intents:
  - id: list_decisions_api_repos__repo_id__decisions_get
    intent: List a repository's architectural decisions
    question: Which architectural decisions have been made in my codebase?
  - id: create_decision_api_repos__repo_id__decisions_post
    intent: Create an architectural decision record
    question: How do I record a new architectural decision in my repo?
  - id: decision_health_api_repos__repo_id__decisions_health_get
    intent: Check a repo's architectural decision health
    question: Are there stale or ungoverned architectural decisions in my codebase?
  - id: decision_counts_api_repos__repo_id__decisions_counts_get
    intent: Count a repo's decisions by status
    question: How many architectural decisions are active, deprecated or withdrawn in my repo?
  - id: decision_lane_counts_api_repos__repo_id__decisions_lane_counts_get
    intent: Count a repo's decisions by review lane
    question: How many architectural decisions are in each review lane of my repo?
  - id: get_decision_graph_api_repos__repo_id__decisions_graph_get
    intent: Get a repo's decision graph
    question: Can I see how architectural decisions relate to each other in my codebase?
  - id: get_decision_settings_api_repos__repo_id__decisions_settings_get
    intent: Get a repo's decision capture settings
    question: What decision capture policy and source registry does my repo use?
  - id: update_decision_settings_api_repos__repo_id__decisions_settings_put
    intent: Update a repo's decision capture settings
    question: How do I change the LLM or discovery settings for architectural decisions?
  phrasing_ops: 13
  slug: repowise-dev-decisions-api
- baseURL: https://api.repowise.dev
  baseurl_source: declared
  description: The doc-drift API from repowise-dev — 2 operation(s) for doc-drift.
  name: repowise-dev Doc Drift API
  phrasing_intents:
  - id: list_doc_drift_api_repos__repo_id__doc_drift_get
    intent: List documentation drift in a repo
    question: Which documentation assertions in my repo no longer match the code?
  - id: doc_drift_references_api_repos__repo_id__doc_drift_references_get
    intent: Find which docs reference a file
    question: Which documentation files mention a given source file?
  phrasing_ops: 2
  slug: repowise-dev-doc-drift-api
- baseURL: https://api.repowise.dev
  baseurl_source: declared
  description: The episodes API from repowise-dev — 4 operation(s) for episodes.
  name: repowise-dev Episodes API
  phrasing_intents:
  - id: list_episodes_api_repos__repo_id__episodes_get
    intent: List episodes in a repo
    question: What episodes have been recorded in a codebase?
  - id: episode_counts_api_repos__repo_id__episodes_counts_get
    intent: Count episodes by tier and kind
    question: How many episodes does a repo have?
  - id: episodes_by_file_api_repos__repo_id__episodes_by_file_get
    intent: List episodes touching a file
    question: Which episodes touched a particular file?
  - id: get_episode_api_repos__repo_id__episodes__episode_id__get
    intent: Get one episode
    question: What does a single episode contain?
  phrasing_ops: 4
  slug: repowise-dev-episodes-api
- baseURL: https://api.repowise.dev
  baseurl_source: declared
  description: The events API from repowise-dev — 1 operation(s) for events.
  name: repowise-dev Events API
  phrasing_intents:
  - id: get_events_api_repos__repo_id__events_get
    intent: List events for a repository
    question: What events have been recorded for a repository?
  phrasing_ops: 1
  slug: repowise-dev-events-api
- baseURL: https://api.repowise.dev
  baseurl_source: declared
  description: The external-systems API from repowise-dev — 5 operation(s) for external-systems.
  name: repowise-dev External Systems API
  phrasing_intents:
  - id: summarize_external_systems_api_repos__repo_id__external_systems_summary_get
    intent: Summarize a repo's external systems
    question: Which external packages are joined to a repo's import evidence?
  - id: external_system_usage_api_repos__repo_id__external_systems__package_key__usage_get
    intent: Show where a package is imported
    question: Where is a given package imported in a repo?
  - id: external_system_importing_files_api_repos__repo_id__external_systems__package_key__graph_files_get
    intent: List files importing a package
    question: Which files import a particular package?
  - id: external_system_relationship_graph_api_repos__repo_id__external_systems__package_key__graph_get
    intent: Show a package's first-party community
    question: Which first-party packages depend on a declared package?
  - id: list_external_systems_api_repos__repo_id__external_systems_get
    intent: List a repo's declared dependencies
    question: What third-party dependencies does a repo declare?
  phrasing_ops: 5
  slug: repowise-dev-external-systems-api
- baseURL: https://api.repowise.dev
  baseurl_source: declared
  description: The feedback API from repowise-dev — 1 operation(s) for feedback.
  name: repowise-dev Feedback API
  phrasing_intents:
  - id: submit_feedback_api_feedback_post
    intent: Submit feedback about the API
    question: How do I report a bug or suggest a feature in the API?
  phrasing_ops: 1
  slug: repowise-dev-feedback-api
- baseURL: https://api.repowise.dev
  baseurl_source: declared
  description: The files API from repowise-dev — 2 operation(s) for files.
  name: repowise-dev Files API
  phrasing_intents:
  - id: files_index_api_repos__repo_id__files_get
    intent: List files in a repo for the Files index
    question: Which files are indexed in a repo for the Files index?
  - id: file_detail_api_repos__repo_id__files__file_path__get
    intent: Get a file's detail across all data sources
    question: What does the Files detail page show for a file?
  phrasing_ops: 2
  slug: repowise-dev-files-api
- baseURL: https://api.repowise.dev
  baseurl_source: declared
  description: The git API from repowise-dev — 13 operation(s) for git.
  name: repowise-dev Git API
  phrasing_intents:
  - id: get_commits_api_repos__repo_id__commits_get
    intent: Get the review-priority queue of commits
    question: Which commits in my repo have the highest review priority?
  - id: get_agent_trend_api_repos__repo_id__commits_agent_trend_get
    intent: See monthly agent attribution trend
    question: How has the share of agent-attributed commits changed month by month?
  - id: get_commit_stats_api_repos__repo_id__commits_stats_get
    intent: Get headline commit aggregates
    question: What are the total commits, fixes and entropy for my repo?
  - id: get_commit_health_summary_api_repos__repo_id__commits_health_summary_get
    intent: Summarize commit health impact
    question: How many of my commits improved or worsened code health?
  - id: get_commit_evolution_api_repos__repo_id__commits_evolution_get
    intent: See the repo's development story arc
    question: What has the development emphasis shifted toward over time?
  - id: get_commit_api_repos__repo_id__commits__sha__get
    intent: Get one commit with its risk breakdown
    question: What does a single commit's risk breakdown look like?
  - id: get_git_metadata_api_repos__repo_id__git_metadata_get
    intent: Get Git metadata for a file
    question: What Git metadata is stored for a specific file?
  - id: get_hotspots_api_repos__repo_id__hotspots_get
    intent: List hotspots ranked by temporal score
    question: Which files are the hottest spots in my repo?
  phrasing_ops: 13
  slug: repowise-dev-git-api
- baseURL: https://api.repowise.dev
  baseurl_source: declared
  description: The graph API from repowise-dev — 15 operation(s) for graph.
  name: repowise-dev Graph API
  phrasing_intents:
  - id: module_graph_api_graph__repo_id__modules_get
    intent: Get the collapsed module graph
    question: How do I see the top-level module structure of a repo as a collapsed graph?
  - id: ego_graph_api_graph__repo_id__ego_get
    intent: Get the N-hop neighborhood of a node
    question: How do I see the immediate neighbors of a given symbol in a repo?
  - id: entry_points_graph_api_graph__repo_id__entry_points_get
    intent: Get the entry-point reachable subgraph
    question: Which files are entry points, and what can I reach from them?
  - id: dead_code_graph_api_graph__repo_id__dead_nodes_get
    intent: Find dead code and its neighbors
    question: Which dead code is connected to live code, and can I see both?
  - id: hot_files_graph_api_graph__repo_id__hot_files_get
    intent: List the most-committed files
    question: Which files have been committed most recently?
  - id: architecture_graph_api_graph__repo_id__architecture_get
    intent: Get a high-level architecture view
    question: How do I see the repo as communities of modules?
  - id: community_slice_api_graph__repo_id__communities__community_id__slice_get
    intent: Get one community's subgraph
    question: How do I drill down into a single community's subgraph?
  - id: list_communities_api_graph__repo_id__communities_get
    intent: List top communities
    question: What are the top communities in my repo by visible member count?
  phrasing_ops: 15
  slug: repowise-dev-graph-api
- baseURL: https://api.repowise.dev
  baseurl_source: declared
  description: The health API from repowise-dev — 3 operation(s) for health.
  name: repowise-dev Health API
  phrasing_intents:
  - id: health_check_health_get
    intent: Check the service liveness and readiness
    question: Is the Repowise service up and ready?
  - id: metrics_metrics_get
    intent: Get Prometheus metrics
    question: Where can I scrape Prometheus metrics from?
  - id: coordinator_health_api_repos__repo_id__health_coordinator_get
    intent: Check coordinator drift for a repo
    question: Is the coordinator for my repository in sync?
  phrasing_ops: 3
  slug: repowise-dev-health-api
- baseURL: https://api.repowise.dev
  baseurl_source: declared
  description: The history API from repowise-dev — 1 operation(s) for history.
  name: repowise-dev History API
  phrasing_intents:
  - id: get_wins_api_repos__repo_id__wins_get
    intent: List wins for a repository
    question: Which findings were resolved in a repo recently?
  phrasing_ops: 1
  slug: repowise-dev-history-api
- baseURL: https://api.repowise.dev
  baseurl_source: declared
  description: The jobs API from repowise-dev — 4 operation(s) for jobs.
  name: repowise-dev Jobs API
  phrasing_intents:
  - id: list_jobs_api_jobs_get
    intent: List documentation generation jobs
    question: Which repos have documentation generation jobs in progress?
  - id: get_job_api_jobs__job_id__get
    intent: Get a documentation generation job
    question: What status is a particular documentation job in?
  - id: cancel_job_api_jobs__job_id__cancel_post
    intent: Cancel a documentation generation job
    question: How do I stop a documentation job that is stuck?
  - id: stream_job_api_jobs__job_id__stream_get
    intent: Stream progress of a generation job
    question: Can I watch a documentation job's progress in real time?
  phrasing_ops: 4
  slug: repowise-dev-jobs-api
- baseURL: https://api.repowise.dev
  baseurl_source: declared
  description: The knowledge-map API from repowise-dev — 1 operation(s) for knowledge-map.
  name: repowise-dev Knowledge Map API
  phrasing_intents:
  - id: get_knowledge_map_api_repos__repo_id__knowledge_map_get
    intent: Get a repo's knowledge map
    question: Who owns most of my codebase?
  phrasing_ops: 1
  slug: repowise-dev-knowledge-map-api
- baseURL: https://api.repowise.dev
  baseurl_source: declared
  description: The mcp API from repowise-dev — 1 operation(s) for mcp.
  name: repowise-dev MCP API
  phrasing_intents:
  - id: get_tool_surface_api_mcp_tools_get
    intent: Get the MCP tool surface
    question: What tools does MCP show in my repo's workspace?
  - id: update_tool_surface_api_mcp_tools_patch
    intent: Update the MCP tool surface
    question: How do I change which tools MCP shows in a repo?
  phrasing_ops: 2
  slug: repowise-dev-mcp-api
- baseURL: https://api.repowise.dev
  baseurl_source: declared
  description: The meta API from repowise-dev — 2 operation(s) for meta.
  name: repowise-dev Meta API
  phrasing_intents:
  - id: get_version_api_meta_version_get
    intent: Get the repowise server version
    question: Which version of repowise is running?
  - id: get_changelog_api_meta_changelog_get
    intent: Get the repowise changelog
    question: What's new in the latest repowise release?
  phrasing_ops: 2
  slug: repowise-dev-meta-api
- baseURL: https://api.repowise.dev
  baseurl_source: declared
  description: The modules API from repowise-dev — 2 operation(s) for modules.
  name: repowise-dev Modules API
  phrasing_intents:
  - id: list_module_health_api_repos__repo_id__modules_health_get
    intent: List module health across a repo
    question: Which modules in my repo have the worst dead code?
  - id: get_module_health_api_repos__repo_id__modules_health__module_path__get
    intent: Get health of one module
    question: What is the health score of a single module?
  phrasing_ops: 2
  slug: repowise-dev-modules-api
- baseURL: https://api.repowise.dev
  baseurl_source: declared
  description: The overview API from repowise-dev — 1 operation(s) for overview.
  name: repowise-dev Overview API
  phrasing_intents:
  - id: overview_summary_api_repos__repo_id__overview_summary_get
    intent: Get the Overview page summary for a repo
    question: What does the Overview page show for a repo at a glance?
  phrasing_ops: 1
  slug: repowise-dev-overview-api
- baseURL: https://api.repowise.dev
  baseurl_source: declared
  description: The owners API from repowise-dev — 4 operation(s) for owners.
  name: repowise-dev Owners API
  phrasing_intents:
  - id: list_owners_api_repos__repo_id__owners_get
    intent: List a repo's owners
    question: Who owns files in my repo, and how much do they own?
  - id: get_owners_summary_api_repos__repo_id__owners_summary_get
    intent: Summarize a repo's ownership
    question: What is the truck factor of my repo?
  - id: get_knowledge_matrix_api_repos__repo_id__owners_knowledge_matrix_get
    intent: Get the knowledge matrix
    question: Who are the top authors of each file in my repo?
  - id: get_owner_api_repos__repo_id__owners__owner_key__get
    intent: Get one owner's profile
    question: What does a specific contributor's profile look like?
  phrasing_ops: 4
  slug: repowise-dev-owners-api
- baseURL: https://api.repowise.dev
  baseurl_source: declared
  description: The pages API from repowise-dev — 6 operation(s) for pages.
  name: repowise-dev Pages API
  phrasing_intents:
  - id: list_pages_api_pages_get
    intent: List wiki pages in a repo
    question: What pages exist in my codebase wiki?
  - id: get_page_by_query_api_pages_lookup_get
    intent: Look up a wiki page by ID in query
    question: How do I fetch a wiki page when its ID has characters that can't go in a path?
  - id: get_page_versions_by_query_api_pages_lookup_versions_get
    intent: Get a wiki page's version history
    question: How do I see the edit history of a wiki page?
  - id: update_page_notes_api_pages_lookup_notes_patch
    intent: Set or clear a page's human notes
    question: How do I add a note pinned above a generated wiki page?
  - id: regenerate_page_by_query_api_pages_lookup_regenerate_post
    intent: Force-regenerate a wiki page
    question: How do I force a wiki page to be rewritten right now?
  - id: get_page_api_pages__page_id__get
    intent: Get a wiki page by ID in path
    question: How do I fetch a wiki page when its ID is in the path?
  phrasing_ops: 6
  slug: repowise-dev-pages-api
- baseURL: https://api.repowise.dev
  baseurl_source: declared
  description: The platform API from repowise-dev — 2 operation(s) for platform.
  name: repowise-dev Platform API
  phrasing_intents:
  - id: get_identity_api_platform_identity_get
    intent: Get my sign-in state and tips switch
    question: Am I signed in to repowise?
  - id: publish_api_platform_publish_post
    intent: Publish an indexed repo
    question: How do I publish an indexed repo to repowise.dev?
  phrasing_ops: 2
  slug: repowise-dev-platform-api
- baseURL: https://api.repowise.dev
  baseurl_source: declared
  description: The providers API from repowise-dev — 5 operation(s) for providers.
  name: repowise-dev Providers API
  phrasing_intents:
  - id: get_providers_api_providers_get
    intent: List AI providers and their status
    question: Which AI providers are available and which is currently active?
  - id: set_active_api_providers_active_patch
    intent: Set the active AI provider
    question: How do I switch the active AI provider and model for my repo?
  - id: add_provider_key_api_providers__provider_id__key_post
    intent: Store an API key for a provider
    question: How do I add an API key for a provider?
  - id: remove_provider_key_api_providers__provider_id__key_delete
    intent: Remove a provider's API key
    question: How do I remove an API key I stored for a provider?
  - id: validate_provider_api_providers__provider_id__validate_post
    intent: Test a provider's configured key
    question: How do I check that a provider's API key actually works?
  - id: get_provider_models_api_providers__provider_id__models_get
    intent: List models a provider offers
    question: Which models does a provider offer?
  phrasing_ops: 6
  slug: repowise-dev-providers-api
- baseURL: https://api.repowise.dev
  baseurl_source: declared
  description: The refactoring API from repowise-dev — 11 operation(s) for refactoring.
  name: repowise-dev Refactoring API
  phrasing_intents:
  - id: get_refactoring_targets_api_repos__repo_id__refactoring_targets_get
    intent: Get ranked refactoring plans for a repo
    question: Which refactoring plans does Repowise suggest for my codebase?
  - id: get_refactoring_opportunities_api_repos__repo_id__refactoring_opportunities_get
    intent: List refactoring opportunities for a repo
    question: What refactoring opportunities are open in my codebase?
  - id: get_refactoring_rollup_api_repos__repo_id__refactoring_summary_get
    intent: Get the refactoring rollup for a repo
    question: How many refactoring opportunities does my repo have in total?
  - id: get_refactoring_opportunity_detail_api_repos__repo_id__refactoring_opportunities__opportunity_id__get
    intent: Get the steps and evidence of one refactoring opportunity
    question: What steps and evidence does a specific refactoring opportunity include?
  - id: get_refactoring_opportunity_prompt_api_repos__repo_id__refactoring_opportunities__opportunity_id__prompt_get
    intent: Get a refactoring opportunity as an agent prompt
    question: Can I get a refactoring opportunity formatted as an agent prompt?
  - id: update_refactoring_opportunity_state_api_repos__repo_id__refactoring_opportunities__opportunity_id__status_patch
    intent: Mark a refactoring opportunity resolved or false positive
    question: How do I mark a refactoring opportunity as resolved?
  - id: get_refactoring_settings_api_repos__repo_id__refactoring_settings_get
    intent: Get refactoring settings for a repo
    question: Is code generation enabled for my repository?
  - id: update_refactoring_settings_api_repos__repo_id__refactoring_settings_put
    intent: Turn code generation on or off for a repo
    question: How do I turn on code generation for refactoring in a repository?
  phrasing_ops: 12
  slug: repowise-dev-refactoring-api
- baseURL: https://api.repowise.dev
  baseurl_source: declared
  description: The repos API from repowise-dev — 12 operation(s) for repos.
  name: repowise-dev Repos API
  phrasing_intents:
  - id: list_repos_api_repos_get
    intent: List registered repositories
    question: Which repositories are registered in my Repowise workspace?
  - id: create_repo_api_repos_post
    intent: Register a new repository
    question: How do I register a new codebase so Repowise can document it?
  - id: repos_summary_api_repos_summary_get
    intent: Get a dashboard summary of all repos
    question: What does the multi-repo dashboard show me at a glance?
  - id: get_repo_api_repos__repo_id__get
    intent: Get a single repository
    question: What are the details of one registered repository?
  - id: update_repo_api_repos__repo_id__patch
    intent: Update a repository's settings
    question: How do I change a registered repository's URL or default branch?
  - id: delete_repo_api_repos__repo_id__delete
    intent: Delete a repository and its data
    question: How do I remove a repository and all its documentation data?
  - id: get_repo_stats_api_repos__repo_id__stats_get
    intent: Get aggregate stats for a repository
    question: What aggregate stats are available for a single repository?
  - id: sync_repo_api_repos__repo_id__sync_post
    intent: Trigger an incremental sync
    question: How do I run an incremental documentation sync for a repo?
  phrasing_ops: 15
  slug: repowise-dev-repos-api
- baseURL: https://api.repowise.dev
  baseurl_source: declared
  description: The search API from repowise-dev — 1 operation(s) for search.
  name: repowise-dev Search API
  phrasing_intents:
  - id: search_api_search_get
    intent: Search wiki pages by semantic or full-text
    question: How do I find a wiki page by semantic similarity?
  phrasing_ops: 1
  slug: repowise-dev-search-api
- baseURL: https://api.repowise.dev
  baseurl_source: declared
  description: The security API from repowise-dev — 2 operation(s) for security.
  name: repowise-dev Security API
  phrasing_intents:
  - id: list_security_findings_api_repos__repo_id__security_get
    intent: List security findings in a repo
    question: What security findings does Repowise have for this repository?
  - id: security_summary_api_repos__repo_id__security_summary_get
    intent: Get a repo's security summary
    question: When did the pattern scan last run for this repo?
  phrasing_ops: 2
  slug: repowise-dev-security-api
- baseURL: https://api.repowise.dev
  baseurl_source: declared
  description: The setup API from repowise-dev — 5 operation(s) for setup.
  name: repowise-dev Setup API
  phrasing_intents:
  - id: get_setup_api_repos__repo_id__setup_get
    intent: Get a repo's setup status
    question: What setup steps are still missing for a repo?
  - id: get_onboarding_api_setup_onboarding_get
    intent: Get per-machine onboarding state
    question: Has the onboarding welcome been seen on this machine?
  - id: patch_onboarding_api_setup_onboarding_patch
    intent: Hide onboarding elements on this machine
    question: Can I hide the setup pill on this machine?
  - id: connect_agent_api_repos__repo_id__setup_agents__target__post
    intent: Connect an agent to a repo
    question: How do I connect an agent to a repository?
  - id: disconnect_agent_api_repos__repo_id__setup_agents__target__delete
    intent: Disconnect an agent from a repo
    question: How do I remove an agent from a repository?
  - id: set_hook_api_repos__repo_id__setup_hooks__name__put
    intent: Install or uninstall a repo hook
    question: How do I install a post-commit hook on a repo?
  - id: add_coverage_api_repos__repo_id__setup_coverage_post
    intent: Add a coverage report to a repo
    question: How do I add a coverage report to a repository?
  phrasing_ops: 7
  slug: repowise-dev-setup-api
- baseURL: https://api.repowise.dev
  baseurl_source: declared
  description: The stats API from repowise-dev — 1 operation(s) for stats.
  name: repowise-dev Stats API
  phrasing_intents:
  - id: stats_highlights_api_repos__repo_id__stats_highlights_get
    intent: Get the Stats page highlights for a repo
    question: What does the Stats page show for a repo?
  phrasing_ops: 1
  slug: repowise-dev-stats-api
- baseURL: https://api.repowise.dev
  baseurl_source: declared
  description: The symbols API from repowise-dev — 4 operation(s) for symbols.
  name: repowise-dev Symbols API
  phrasing_intents:
  - id: search_symbols_api_symbols_get
    intent: Search symbols by name, kind or language
    question: How do I find a function or class by name across a codebase?
  - id: symbol_detail_api_symbols_detail_get
    intent: Get full detail for a symbol
    question: What does the symbol entity page show for a function?
  - id: lookup_by_name_api_symbols_by_name__name__get
    intent: Look up symbols by exact or fuzzy name
    question: How do I find a symbol by its exact name?
  - id: get_symbol_api_symbols__symbol_db_id__get
    intent: Get a symbol by its database ID
    question: How do I fetch a symbol when I only have its database ID?
  phrasing_ops: 4
  slug: repowise-dev-symbols-api
- baseURL: https://api.repowise.dev
  baseurl_source: declared
  description: The webhooks API from repowise-dev — 3 operation(s) for webhooks.
  name: repowise-dev Webhooks API
  phrasing_intents:
  - id: github_webhook_api_webhooks_github_post
    intent: Receive GitHub webhook events
    question: How does repowise receive GitHub push events for sync?
  - id: gitlab_webhook_api_webhooks_gitlab_post
    intent: Receive GitLab webhook events
    question: How do I deliver GitLab push events to repowise?
  - id: gitea_webhook_api_webhooks_gitea_post
    intent: Receive Gitea and Forgejo webhook events
    question: Can one endpoint handle both Gitea and Forgejo webhooks?
  phrasing_ops: 3
  slug: repowise-dev-webhooks-api
- baseURL: https://api.repowise.dev
  baseurl_source: declared
  description: The workspace API from repowise-dev — 18 operation(s) for workspace.
  name: repowise-dev Workspace API
  phrasing_intents:
  - id: get_workspace_api_workspace_get
    intent: Get workspace metadata and stats
    question: What does my workspace look like and how many contracts does it hold?
  - id: get_contracts_api_workspace_contracts_get
    intent: List contracts across the workspace
    question: Which HTTP contracts are declared across my repos?
  - id: get_contract_detail_api_workspace_contracts_detail_get
    intent: Get one contract's schema and links
    question: What schema does a specific contract declare, and which files call it?
  - id: get_co_changes_api_workspace_co_changes_get
    intent: List cross-repo co-change pairs
    question: Which files in different repos change together?
  - id: get_co_change_structure_api_workspace_co_changes_structure_get
    intent: See the structure behind a co-change pair
    question: What contract links connect the files in a co-change pair?
  - id: get_workspace_graph_api_workspace_graph_get
    intent: Get the cross-repo contract and co-change graph
    question: How are my repos connected by contracts and co-changes?
  - id: get_system_graph_api_workspace_system_graph_get
    intent: Get the service-level system graph
    question: Which services call which others in my system?
  - id: get_diagnostics_api_workspace_diagnostics_get
    intent: Get cross-repo link extraction diagnostics
    question: Why is my cross-repo link count so low?
  phrasing_ops: 18
  slug: repowise-dev-workspace-api
artifact_total: 117
common:
- group: other
  href: https://artifacts.apis.io/repowise-dev/capabilities/repowise-dev-capability-edges.yml
  title: repowise-dev Business Capability Map
  type: CapabilityMap
  url: capabilities/repowise-dev-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/repowise-dev/agentic-access/repowise-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/repowise-dev-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/repowise-dev/plans/repowise-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/repowise-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/repowise-dev/rules/repowise-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/repowise-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/repowise-dev/json-ld/repowise-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/repowise-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/repowise-dev/vocabulary/repowise-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/repowise-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/repowise-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/repowise-dev/data-model/repowise-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/repowise-dev-data-model.yml
- group: design
  href: https://artifacts.apis.io/repowise-dev/components/repowise-dev-components.yml
  title: ''
  type: Components
  url: components/repowise-dev-components.yml
- group: build
  href: https://artifacts.apis.io/repowise-dev/cli/repowise-dev-cli.yml
  title: ''
  type: CLI
  url: cli/repowise-dev-cli.yml
- group: auth
  href: https://artifacts.apis.io/repowise-dev/authentication/repowise-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/repowise-dev-authentication.yml
- group: design
  href: https://artifacts.apis.io/repowise-dev/errors/repowise-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/repowise-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/repowise-dev/conformance/repowise-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/repowise-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/repowise-dev/llms/repowise-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/repowise-dev-llms.txt
- group: auth
  href: https://artifacts.apis.io/repowise-dev/well-known/repowise-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/repowise-dev-security.txt
- group: agent
  href: https://artifacts.apis.io/repowise-dev/well-known/repowise-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/repowise-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/repowise-dev/hosts/repowise-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/repowise-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/repowise-dev/vendors/repowise-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/repowise-dev-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://repowise.dev/legal/terms
- group: auth
  title: ''
  type: Security
  url: https://repowise.dev/legal/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://repowise.dev/legal/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://repowise.dev/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.repowise.dev/getting-started/what-is-repowise
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.repowise.dev\\\
- group: docs
  title: ''
  type: APIReference
  url: https://docs.repowise.dev/llms-full.txt
- group: auth
  href: https://artifacts.apis.io/repowise-dev/security/repowise-dev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/repowise-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/repowise-dev/security/repowise-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/repowise-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://repowise.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://repowise.dev/docs
- group: company
  title: ''
  type: Blog
  url: https://repowise.dev/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://repowise.dev/pricing
- group: start
  title: ''
  type: SignUp
  url: https://repowise.dev/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/repowise
- group: commercial
  href: https://artifacts.apis.io/repowise-dev/terms/repowise-dev-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/repowise-dev-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/repowise-dev/privacy/repowise-dev-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/repowise-dev-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/repowise-dev/eligibility/repowise-dev-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/repowise-dev-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/repowise-dev/ai-preferences/repowise-dev-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/repowise-dev-ai-preferences.yml
created: '2026-10-30'
description: Repowise is an open-source (AGPL-3.0) codebase intelligence platform that indexes any repository once and serves both AI coding agents and the humans accountable for the code. It provides queryable architecture documentation, a dependency graph, git intelligence, architectural decisions, and ten MCP tools for Claude Code, Cursor, Cline, and Codex. For teams, it offers a defect‑validated code‑health score.
finops:
- has_sources: true
  method: derived
  name: repowise-dev Finops
  primary_unit: ''
  service_category: ''
  slug: repowise-dev-finops
  template: true
image: https://repowise.dev/repowise-logo.png
json_schemas:
- name: ActionStateRequest
  property_count: 3
  slug: repowise-dev-action-state-request
- name: ActionStateResponse
  property_count: 3
  slug: repowise-dev-action-state-response
- name: ActionsResponse
  property_count: 8
  slug: repowise-dev-actions-response
- name: AgentPromptResponse
  property_count: 3
  slug: repowise-dev-agent-prompt-response
- name: ArchitectureViewResponse
  property_count: 14
  slug: repowise-dev-architecture-view-response
- name: AreaDetailResponse
  property_count: 10
  slug: repowise-dev-area-detail-response
- name: AreaTreeResponse
  property_count: 5
  slug: repowise-dev-area-tree-response
- name: BlastRadiusRequest
  property_count: 2
  slug: repowise-dev-blast-radius-request
- name: BlastRadiusResponse
  property_count: 11
  slug: repowise-dev-blast-radius-response
- name: C4L1Response
  property_count: 4
  slug: repowise-dev-c4-l1-response
- name: C4L2Response
  property_count: 3
  slug: repowise-dev-c4-l2-response
- name: C4L3Response
  property_count: 4
  slug: repowise-dev-c4-l3-response
- name: ChangeListResponse
  property_count: 6
  slug: repowise-dev-change-list-response
- name: ChangeRecord
  property_count: 23
  slug: repowise-dev-change-record
- name: ChangelogResponse
  property_count: 1
  slug: repowise-dev-changelog-response
- name: ChatArtifactEnvelope
  property_count: 10
  slug: repowise-dev-chat-artifact-envelope
- name: ChatSessionMessageRequest
  property_count: 6
  slug: repowise-dev-chat-session-message-request
- name: ChatSessionOpenRequest
  property_count: 6
  slug: repowise-dev-chat-session-open-request
- name: ChatSessionResponse
  property_count: 11
  slug: repowise-dev-chat-session-response
- name: ChatTurnResultResponse
  property_count: 17
  slug: repowise-dev-chat-turn-result-response
- name: ClaudeMdGenerateResponse
  property_count: 3
  slug: repowise-dev-claude-md-generate-response
- name: ClaudeMdResponse
  property_count: 4
  slug: repowise-dev-claude-md-response
- name: CommitDetailResponse
  property_count: 30
  slug: repowise-dev-commit-detail-response
- name: ConversationResponse
  property_count: 7
  slug: repowise-dev-conversation-response
- name: CoordinatorHealthResponse
  property_count: 11
  slug: repowise-dev-coordinator-health-response
- name: CouplingAreasResponse
  property_count: 5
  slug: repowise-dev-coupling-areas-response
- name: CouplingGraphResponse
  property_count: 6
  slug: repowise-dev-coupling-graph-response
- name: CoverageResponse
  property_count: 7
  slug: repowise-dev-coverage-response
- name: DeadCodeAnalyzeResponse
  property_count: 3
  slug: repowise-dev-dead-code-analyze-response
- name: DeadCodeFindingResponse
  property_count: 20
  slug: repowise-dev-dead-code-finding-response
- name: DeadCodePatchRequest
  property_count: 2
  slug: repowise-dev-dead-code-patch-request
- name: DeadCodeSummaryResponse
  property_count: 8
  slug: repowise-dev-dead-code-summary-response
- name: DecisionRecordResponse
  property_count: 33
  slug: repowise-dev-decision-record-response
- name: DocDriftReferencesResponse
  property_count: 8
  slug: repowise-dev-doc-drift-references-response
- name: DocDriftResponse
  property_count: 4
  slug: repowise-dev-doc-drift-response
- name: EpisodeCountsResponse
  property_count: 4
  slug: repowise-dev-episode-counts-response
- name: EpisodeDetail
  property_count: 13
  slug: repowise-dev-episode-detail
- name: EpisodeListResponse
  property_count: 3
  slug: repowise-dev-episode-list-response
- name: EventListResponse
  property_count: 4
  slug: repowise-dev-event-list-response
- name: ExternalSystemImportingFilesResponse
  property_count: 9
  slug: repowise-dev-external-system-importing-files-response
- name: ExternalSystemRelationshipGraphResponse
  property_count: 21
  slug: repowise-dev-external-system-relationship-graph-response
- name: ExternalSystemsResponse
  property_count: 6
  slug: repowise-dev-external-systems-response
- name: ExternalSystemsSummaryResponse
  property_count: 17
  slug: repowise-dev-external-systems-summary-response
- name: FeedbackRequest
  property_count: 4
  slug: repowise-dev-feedback-request
- name: FeedbackResponse
  property_count: 1
  slug: repowise-dev-feedback-response
- name: FixItem
  property_count: 20
  slug: repowise-dev-fix-item
- name: GitMetadataResponse
  property_count: 41
  slug: repowise-dev-git-metadata-response
- name: HealthFindingResponse
  property_count: 15
  slug: repowise-dev-health-finding-response
- name: HealthFindingWithSymbolResponse
  property_count: 16
  slug: repowise-dev-health-finding-with-symbol-response
- name: HealthResponse
  property_count: 3
  slug: repowise-dev-health-response
- name: HealthTrendResponse
  property_count: 9
  slug: repowise-dev-health-trend-response
- name: JobResponse
  property_count: 16
  slug: repowise-dev-job-response
- name: KnowledgeMapResponse
  property_count: 3
  slug: repowise-dev-knowledge-map-response
- name: McpToolSurfaceResponse
  property_count: 4
  slug: repowise-dev-mcp-tool-surface-response
- name: PackageUsageResponse
  property_count: 8
  slug: repowise-dev-package-usage-response
- name: PatchCoverageResponse
  property_count: 13
  slug: repowise-dev-patch-coverage-response
- name: PeriodHealthSummaryResponse
  property_count: 13
  slug: repowise-dev-period-health-summary-response
- name: RefactoringPlanDetailResponse
  property_count: 27
  slug: repowise-dev-refactoring-plan-detail-response
- name: SavingsResponse
  property_count: 39
  slug: repowise-dev-savings-response
- name: SuspectsRequest
  property_count: 6
  slug: repowise-dev-suspects-request
- name: SuspectsResponse
  property_count: 7
  slug: repowise-dev-suspects-response
- name: UpdateMcpToolsRequest
  property_count: 2
  slug: repowise-dev-update-mcp-tools-request
- name: VersionResponse
  property_count: 10
  slug: repowise-dev-version-response
- name: WinsResponse
  property_count: 7
  slug: repowise-dev-wins-response
- name: WorkspaceExtractionDiagnostics
  property_count: 24
  slug: repowise-dev-workspace-extraction-diagnostics
- name: ZoomMapResponse
  property_count: 8
  slug: repowise-dev-zoom-map-response
jsonld:
- class_count: 120
  name: Repowise Dev Context
  property_count: 453
  slug: repowise-dev-context
layout: provider
modified: '2026-10-30'
name: repowise-dev
nav: Providers
network: true
overview: 'repowise-dev publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 41 APIs, including Actions API, Areas API, Blast Radius API, and 38 more. Tagged areas include Code Intelligence, Artificial Intelligence, Open Source, Developer Tools, and MCP.


  The repowise-dev catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  repowise-dev''s developer surface includes CLI, authentication, changelog, getting-started guide, API reference, documentation, engineering blog, and 30 more developer resources.'
plans:
- name: repowise-dev Plans Pricing
  plan_count: 4
  slug: repowise-dev-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 0
  name: repowise-dev Rate Limits
  slug: repowise-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: repowise-dev API Rules
  rule_count: 13
  severity_counts:
    error: 9
    hint: 0
    info: 1
    warn: 3
  slug: repowise-dev-rules
score:
  band: strong
  composite: 62.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.06
      facet: regulatory
      mean: 15.1
      score: 28.8
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 57.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.78
  coverage:
    artifact_dirs: 44
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 61.9
    developer_ergonomics: 62.1
    discoverability: 83.9
    operational_transparency: 28.6
  previous_composite: 62.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 41
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
screenshot: https://apis.io/screenshots/repowise-dev/repowise-dev-2026-11-03T142158.png
security:
- kind: authentication
  name: repowise-dev Authentication
  slug: repowise-dev-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: repowise-dev Domain Security
  slug: repowise-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: repowise-dev Vulnerability Disclosure
  slug: repowise-dev-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: list-repos
  slug: repowise-dev-list-repos
  url: https://artifacts.apis.io/repowise-dev/skills/repowise-dev-list-repos.md
slug: repowise-dev
tags:
- Code Intelligence
- Artificial Intelligence
- Open Source
- Developer Tools
- MCP
website: https://repowise.dev/
---
