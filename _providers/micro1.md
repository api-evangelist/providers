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
    agent_card: conformant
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
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: platform
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: micro1 Agentic Access
  operation_count: 18
  slug: micro1-agentic-access
  summary_line: 18 operations · 9 acting
api_count: 1
apis:
- baseURL: https://public.api.micro1.ai
  baseurl_source: declared
  description: The Interview API from micro1 — 5 operation(s) for interview.
  name: micro1 Interview API
  slug: micro1-interview-api
- baseURL: https://public.api.micro1.ai
  baseurl_source: declared
  description: The Interview Reports API from micro1 — 2 operation(s) for interview reports.
  name: micro1 Interview Reports API
  slug: micro1-interview-reports-api
- baseURL: https://public.api.micro1.ai
  baseurl_source: declared
  description: The Invite Candidate API from micro1 — 2 operation(s) for invite candidate.
  name: micro1 Invite Candidate API
  slug: micro1-invite-candidate-api
- baseURL: https://public.api.micro1.ai
  baseurl_source: declared
  description: The Job API from micro1 — 1 operation(s) for job.
  name: micro1 Job API
  slug: micro1-job-api
- baseURL: https://public.api.micro1.ai
  baseurl_source: declared
  description: The Job Applicant API from micro1 — 3 operation(s) for job applicant.
  name: micro1 Job Applicant API
  slug: micro1-job-applicant-api
- baseURL: https://public.api.micro1.ai
  baseurl_source: declared
  description: The Webhook API from micro1 — 3 operation(s) for webhook.
  name: micro1 Webhook API
  slug: micro1-webhook-api
artifact_total: 17
asyncapis:
- description: ''
  name: Micro1 Webhooks
  slug: micro1-webhooks
collections:
- collection_type: open
  name: micro1 Public API
  slug: open-micro1-ai-recruiter
common:
- group: other
  href: https://artifacts.apis.io/micro1/capabilities/micro1-capability-edges.yml
  title: micro1 Business Capability Map
  type: CapabilityMap
  url: capabilities/micro1-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.micro1.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://ai-recruiter.micro1.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://ai-recruiter.micro1.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://ai-recruiter.micro1.ai/api-reference/getting-started/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://ai-recruiter.micro1.ai/api-reference/getting-started/introduction
- group: company
  title: ''
  type: Blog
  url: https://www.micro1.ai/blog
- group: operate
  title: ''
  type: Support
  url: mailto:support@micro1.ai
- group: start
  title: ''
  type: SignUp
  url: https://www.zara.micro1.ai/
- group: start
  title: ''
  type: Login
  url: https://talent.micro1.ai/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.micro1.ai/legal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.micro1.ai/legal/privacy-policy
- group: agent
  href: https://artifacts.apis.io/micro1/llms/micro1-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/micro1-llms.txt
- group: agent
  href: https://artifacts.apis.io/micro1/well-known/micro1-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/micro1-well-known.yml
- group: other
  href: https://artifacts.apis.io/micro1/a2a/micro1-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/micro1-a2a.yml
- group: agent
  href: https://artifacts.apis.io/micro1/mcp/micro1-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/micro1-mcp.yml
- group: build
  href: https://artifacts.apis.io/micro1/mcp/micro1-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/micro1-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/micro1/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/micro1/agentic-access/micro1-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/micro1-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/micro1/authentication/micro1-authentication.yml
  title: ''
  type: Authentication
  url: authentication/micro1-authentication.yml
- group: design
  href: https://artifacts.apis.io/micro1/conventions/micro1-conventions.yml
  title: ''
  type: Conventions
  url: conventions/micro1-conventions.yml
- group: design
  href: https://artifacts.apis.io/micro1/conformance/micro1-conformance.yml
  title: ''
  type: Conformance
  url: conformance/micro1-conformance.yml
- group: design
  href: https://artifacts.apis.io/micro1/errors/micro1-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/micro1-problem-types.yml
- group: design
  href: https://artifacts.apis.io/micro1/lifecycle/micro1-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/micro1-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/micro1/data-model/micro1-data-model.yml
  title: ''
  type: DataModel
  url: data-model/micro1-data-model.yml
- group: design
  href: https://artifacts.apis.io/micro1/asyncapi/micro1-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/micro1-webhooks.yml
- group: other
  href: https://artifacts.apis.io/micro1/overlays/micro1-ai-recruiter-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/micro1-ai-recruiter-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/micro1/security/micro1-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/micro1-domain-security.yml
- group: other
  href: https://artifacts.apis.io/micro1/privacy/micro1-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/micro1-privacy-policy.yml
created: '2026-07-31'
description: 'micro1 is an AI-native talent and human-data company. Its AI recruiter, Zara, runs conversational technical interviews at scale — generating role-specific questions from the skills you want tested, branching in real time, adding an optional coding exercise, and returning a structured report with per-skill AI ratings, CEFR-style soft-skill scores, a proctoring integrity score, transcripts and session recordings. The company also operates an expert-human-data business (Realm reinforcement- learning environments, Cortex agent evaluations, and robotics data collection) that supplies training and evaluation data to frontier AI labs. The micro1 Public API exposes the AI-interview platform: create standard or custom-question interviews, invite candidates, list jobs and job applicants, retrieve completed reports and recordings, and register webhooks so an ATS is notified in real time when interviews start, reports are generated, recordings finish processing, or resume scores land.'
image: https://cdn.prod.website-files.com/6a04bd23eb9d40f76dac1249/6a21b7903ec396493b15c2a1_OG%20(52)%20(1).jpg
layout: provider
mcp_servers:
- description: micro1 operates a live, anonymous (unauthenticated) remote MCP server on its documentation host at https://ai-recruiter.micro1.ai/mcp. It responded to a real `initialize` handshake and a real `tools/l
  name: micro1 API
  slug: micro1-api
modified: '2026-07-31'
name: micro1
nav: Providers
network: true
overview: 'micro1 publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Interview API, Interview Reports API, Invite Candidate API, and 3 more. Tagged areas include Company, Recruiting, Hiring, AI Interviews, and Talent Assessment.


  The micro1 catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  micro1''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, signup flow, authentication, and 22 more developer resources.'
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 112
  extends:
  - spectral:oas
  name: micro1 API Rules
  rule_count: 71
  severity_counts:
    error: 69
    hint: 0
    info: 1
    warn: 1
  slug: micro1-rules
score:
  band: developing
  composite: 43.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.02
      facet: regulatory
      mean: 18.8
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.98
  coverage:
    artifact_dirs: 29
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 18.2
    contract_quality: 65.1
    developer_ergonomics: 62.8
    discoverability: 75.0
    operational_transparency: 7.1
  previous_composite: 43.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 6
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/micro1/micro1-2026-08-07T172821.png
security:
- kind: authentication
  name: micro1 Authentication
  slug: micro1-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: micro1 Domain Security
  slug: micro1-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: Run a job applicant pipeline
  slug: micro1-job-applicant-pipeline
  url: https://artifacts.apis.io/micro1/skills/micro1-job-applicant-pipeline.md
- name: Micro1
  slug: micro1-recruiter-skill
  url: https://artifacts.apis.io/micro1/skills/micro1-recruiter-skill.md
- name: Screen candidates with an AI interview
  slug: micro1-screen-candidates
  url: https://artifacts.apis.io/micro1/skills/micro1-screen-candidates.md
- name: Keep an ATS in sync with micro1 webhooks
  slug: micro1-webhook-ats-sync
  url: https://artifacts.apis.io/micro1/skills/micro1-webhook-ats-sync.md
slug: micro1
tags:
- Company
- Recruiting
- Hiring
- AI Interviews
- Talent Assessment
- Candidate Screening
- Applicant Tracking
- Human Resources
- Proctoring
- Webhook
- Agent-Native
- AI Training Data
- A2A
website: https://www.micro1.ai/
---
