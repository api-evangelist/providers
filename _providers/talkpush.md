---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.7
  scored_at: '2026-12-20'
agentic_access:
- acting_count: 23
  human_in_the_loop: 0
  name: TalkPush Agentic Access
  operation_count: 44
  slug: talkpush-agentic-access
  summary_line: 44 operations · 23 acting
api_count: 1
apis:
- baseURL: https://your-company.talkpush.com/api/talkpush_services
  baseurl_source: declared
  description: Collection of endpoints related to AI Agents (SmartCall Settings). Agents are configurable AI-powered voice/interview agents that can be linked to campaigns, question sets, and candidate attribute ext
  name: TalkPush Agents API
  slug: talkpush-agents-api-api
- baseURL: https://your-company.talkpush.com/api/talkpush_services
  baseurl_source: declared
  description: Collection of endpoints related to calls data
  name: TalkPush Calls API
  slug: talkpush-calls-api-api
- baseURL: https://your-company.talkpush.com/api/talkpush_services
  baseurl_source: declared
  description: Collection of endpoints related to Talkpush Campaigns
  name: TalkPush Campaigns API
  slug: talkpush-campaigns-api-api
- baseURL: https://your-company.talkpush.com/api/talkpush_services
  baseurl_source: declared
  description: List and create candidate (lead) custom attribute definitions at the company level. Definitions appear in the recruiter UI and can be written on leads via the `others` field using the attribute key. B
  name: TalkPush Candidate Attributes API
  slug: talkpush-candidate-attributes-api-api
- baseURL: https://your-company.talkpush.com/api/talkpush_services
  baseurl_source: declared
  description: Collection of endpoints related to Document Tags (Templates)
  name: TalkPush Document Tags API
  slug: talkpush-document-tags-api-api
- baseURL: https://your-company.talkpush.com/api/talkpush_services
  baseurl_source: declared
  description: Collection of endpoints related to folders
  name: TalkPush Folders API
  slug: talkpush-folders-api-api
- baseURL: https://your-company.talkpush.com/api/talkpush_services
  baseurl_source: declared
  description: 'Collection of endpoints related to candidate labels. Labels are simple, company-wide tags that recruiters use to flag and filter candidates (for example: "Priority", "Referral", "Needs Review"). The s'
  name: TalkPush Labels API
  slug: talkpush-labels-api-api
- baseURL: https://your-company.talkpush.com/api/talkpush_services
  baseurl_source: declared
  description: Collection of endpoints related to leads management
  name: TalkPush Leads API
  slug: talkpush-leads-api-api
- baseURL: https://your-company.talkpush.com/api/talkpush_services
  baseurl_source: declared
  description: 'Endpoint for listing the company''s managers (platform users with role-based permissions). Use the returned IDs to discover valid managers before assigning them to campaign permissions, targeting them '
  name: TalkPush Managers API
  slug: talkpush-managers-api-api
- baseURL: https://your-company.talkpush.com/api/talkpush_services
  baseurl_source: declared
  description: Endpoints for managing Message Templates — the structured, token-based messages used by autoflows and integrations for standardised communications (interview invitations, rejection notices, offer lett
  name: TalkPush Message Templates API
  slug: talkpush-message-templates-api-api
- baseURL: https://your-company.talkpush.com/api/talkpush_services
  baseurl_source: declared
  description: Collection of endpoints related to sending messages
  name: TalkPush Messaging API
  slug: talkpush-messaging-api-api
- baseURL: https://your-company.talkpush.com/api/talkpush_services
  baseurl_source: declared
  description: Endpoint for listing the company's candidate movement reasons — the configurable Shortlist Reasons and Reject Reasons that recruiters select when shortlisting or rejecting a candidate. Use these IDs/n
  name: TalkPush Movement Reasons API
  slug: talkpush-movement-reasons-api-api
- baseURL: https://your-company.talkpush.com/api/talkpush_services
  baseurl_source: declared
  description: Collection of endpoints related to RMS Integration
  name: TalkPush Requisition Management System API
  slug: talkpush-requisition-management-system-api
- baseURL: https://your-company.talkpush.com/api/talkpush_services
  baseurl_source: declared
  description: 'Endpoint for discovering the message tokens available for use inside Message Templates. Returns both system-level reserved tokens (e.g. `candidate_name`, `job_title`) and any custom tokens configured '
  name: TalkPush Tokens API
  slug: talkpush-tokens-api-api
artifact_total: 35
collections:
- collection_type: open
  name: Talkpush Agents API API
  slug: open-talkpush-agents-api-api
- collection_type: open
  name: Talkpush Agents API Calls API API
  slug: open-talkpush-calls-api-api
- collection_type: open
  name: Talkpush Agents API Campaigns API API
  slug: open-talkpush-campaigns-api-api
- collection_type: open
  name: Talkpush Agents API Candidate Attributes API API
  slug: open-talkpush-candidate-attributes-api-api
- collection_type: open
  name: Talkpush Agents API Document Tags API API
  slug: open-talkpush-document-tags-api-api
- collection_type: open
  name: Talkpush Agents API Folders API API
  slug: open-talkpush-folders-api-api
- collection_type: open
  name: Talkpush Agents API Labels API API
  slug: open-talkpush-labels-api-api
- collection_type: open
  name: Talkpush Agents API Leads API API
  slug: open-talkpush-leads-api-api
- collection_type: open
  name: Talkpush Agents API Managers API API
  slug: open-talkpush-managers-api-api
- collection_type: open
  name: Talkpush Agents API Message Templates API API
  slug: open-talkpush-message-templates-api-api
- collection_type: open
  name: Talkpush Agents API Messaging API API
  slug: open-talkpush-messaging-api-api
- collection_type: open
  name: Talkpush Agents API Movement Reasons API API
  slug: open-talkpush-movement-reasons-api-api
- collection_type: open
  name: Talkpush Agents API Requisition Management System API
  slug: open-talkpush-requisition-management-system-api
- collection_type: open
  name: Talkpush Agents API Tokens API API
  slug: open-talkpush-tokens-api-api
common:
- group: other
  href: https://artifacts.apis.io/talkpush/capabilities/talkpush-capability-edges.yml
  title: TalkPush Business Capability Map
  type: CapabilityMap
  url: capabilities/talkpush-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/talkpush/overlays/talkpush-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/talkpush-openapi-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/talkpush/security/talkpush-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/talkpush-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/talkpush/agentic-access/talkpush-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/talkpush-agentic-access.yml
- group: company
  title: ''
  type: Website
  url: https://www.talkpush.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.talkpush.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.talkpush.com/docs/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://docs.talkpush.com/reference/get_campaigns
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.talkpush.com/docs/getting-started
- group: agent
  href: https://artifacts.apis.io/talkpush/llms/talkpush-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/talkpush-llms.txt
- group: operate
  title: ''
  type: Support
  url: https://help.talkpush.com/en/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.talkpush.com/en/
- group: company
  title: ''
  type: Blog
  url: https://www.talkpush.com/talkpush-blog-all
- group: commercial
  title: ''
  type: Pricing
  url: https://www.talkpush.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://talkpush.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://talkpush.com/privacy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/talkpush
- group: build
  title: ''
  type: Integrations
  url: https://www.talkpush.com/integrations
- group: auth
  href: https://artifacts.apis.io/talkpush/authentication/talkpush-authentication.yml
  title: ''
  type: Authentication
  url: authentication/talkpush-authentication.yml
- group: agent
  href: https://artifacts.apis.io/talkpush/mcp/talkpush-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/talkpush-mcp.yml
- group: design
  href: https://artifacts.apis.io/talkpush/errors/talkpush-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/talkpush-problem-types.yml
- group: design
  href: https://artifacts.apis.io/talkpush/conventions/talkpush-conventions.yml
  title: ''
  type: Conventions
  url: conventions/talkpush-conventions.yml
- group: design
  href: https://artifacts.apis.io/talkpush/data-model/talkpush-data-model.yml
  title: ''
  type: DataModel
  url: data-model/talkpush-data-model.yml
- group: design
  href: https://artifacts.apis.io/talkpush/conformance/talkpush-conformance.yml
  title: ''
  type: Conformance
  url: conformance/talkpush-conformance.yml
- group: agent
  href: https://artifacts.apis.io/talkpush/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/talkpush/terms/talkpush-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/talkpush-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/talkpush/privacy/talkpush-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/talkpush-privacy-policy.yml
created: '2026-07-17'
description: 'TalkPush is a conversational recruiting and recruitment-automation CRM that helps high-volume employers source, screen, and engage job candidates across messaging channels (WhatsApp, SMS, Messenger, email) and AI voice agents. Its public REST API — the Talkpush API v2.0 — lets you plug external lead sources and HR/ATS technology into the platform: create and search leads (campaign invitations), manage recruiting campaigns and folders, run and complete interviews, send quick-reply and message templates, configure AI calling agents, and manage company labels, candidate attributes, movement reasons, and managers. Authentication is via an api_key query parameter, and the docs are published on a ReadMe developer hub with an llms.txt index for AI agents. Surfaced as a Seedcamp portfolio company and enriched by the API Evangelist pipeline from TalkPush''s own published developer documentation.'
image: https://files.readme.io/2a5f3f7-small-logov1.png
layout: provider
modified: '2026-09-16'
name: TalkPush
nav: Providers
network: true
overview: 'TalkPush publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Agents API, Calls API, Campaigns API, and 11 more. Tagged areas include Company, Recruiting, Recruitment Automation, Human Resources, and Hiring.


  The TalkPush catalog on APIs.io includes 1 Spectral governance ruleset.


  TalkPush''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, authentication, and 20 more developer resources.'
random_paper: 36
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: TalkPush API Rules
  rule_count: 55
  severity_counts:
    error: 46
    hint: 0
    info: 4
    warn: 5
  slug: talkpush-rules
score:
  band: thin
  composite: 33.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.31
      facet: regulatory
      mean: 18.8
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.17
  coverage:
    artifact_dirs: 25
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.4
  facets:
    access_clarity: 34.0
    contract_governance: 18.2
    contract_quality: 50.3
    developer_ergonomics: 20.3
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 32.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 14
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 20.9
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/talkpush/talkpush-2026-09-02T162500.png
security:
- kind: authentication
  name: TalkPush Authentication
  slug: talkpush-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: TalkPush Domain Security
  slug: talkpush-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: Configure an AI calling agent and review its calls
  slug: talkpush-configure-ai-agent
- name: Create and manage a recruiting campaign
  slug: talkpush-manage-campaign
- name: Source and manage a recruiting lead
  slug: talkpush-source-and-manage-lead
slug: talkpush
tags:
- Company
- Recruiting
- Recruitment Automation
- Human Resources
- Hiring
- Applicant Tracking
- Conversational AI
- Messaging
- CRM
website: https://www.talkpush.com
---
