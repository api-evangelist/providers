---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 34.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: RunComfy provides a cloud platform for ComfyUI with APIs for image generation, workflow automation, and model management. Documentation is at https://docs.runcomfy.com/.
  name: RunComfy API
  slug: runcomfy-api
artifact_total: 5
asyncapis:
- description: ''
  name: Runcomfy Com Webhooks
  slug: runcomfy-com-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/runcomfy-com/plans/runcomfy-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/runcomfy-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/runcomfy-com/asyncapi/runcomfy-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/runcomfy-com-webhooks.yml
- group: build
  href: https://artifacts.apis.io/runcomfy-com/cli/runcomfy-com-cli.yml
  title: ''
  type: CLI
  url: cli/runcomfy-com-cli.yml
- group: auth
  href: https://artifacts.apis.io/runcomfy-com/authentication/runcomfy-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/runcomfy-com-authentication.yml
- group: agent
  href: https://artifacts.apis.io/runcomfy-com/llms/runcomfy-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/runcomfy-com-llms.txt
- group: other
  href: https://artifacts.apis.io/runcomfy-com/a2a/runcomfy-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/runcomfy-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/runcomfy-com/well-known/runcomfy-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/runcomfy-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/runcomfy-com/hosts/runcomfy-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/runcomfy-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/runcomfy-com/vendors/runcomfy-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/runcomfy-com-vendors.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.runcomfy.net`
- group: auth
  href: https://artifacts.apis.io/runcomfy-com/security/runcomfy-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/runcomfy-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://runcomfy.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.runcomfy.com/
- group: docs
  title: ''
  type: APIReference
  url: https://www.runcomfy.com/comfyui-api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.runcomfy.com/serverless/quickstart.md
- group: commercial
  title: ''
  type: Pricing
  url: https://www.runcomfy.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.runcomfy.com/legal/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.runcomfy.com/legal/privacy
- group: build
  title: ''
  type: Postman
  url: https://docs.runcomfy.com/integrations/postman.md
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.runcomfy.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.runcomfy.com/.well-known/skills/index.json
coverage:
  checked: '2026-10-31'
  detail: No public OpenAPI or other machine‑readable contract was found despite documentation pages.
  evidence:
  - status: 404
    url: https://docs.runcomfy.com/openapi.json
  - status: 0
    url: https://api.runcomfy.com/openapi.json
  reason: no-developer-program
  state: none
created: '2026-10-31'
description: RunComfy provides a cloud platform for ComfyUI, offering fast GPU‑accelerated AI image generation and workflow automation via scalable APIs. Users can run, train, and deploy ComfyUI workflows without setup, leveraging on‑demand GPU resources, model libraries, and a serverless environment. The service targets creators, artists, and developers seeking zero‑ops AI tooling.
layout: provider
modified: '2026-10-31'
name: RunComfy
nav: Providers
network: true
overview: 'RunComfy is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Cloud, Image Generation, Workflow Automation, and ComfyUI.


  The RunComfy catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  RunComfy''s developer surface includes CLI, authentication, documentation, API reference, getting-started guide, pricing, and 15 more developer resources.'
plans:
- name: RunComfy Plans Pricing
  plan_count: 2
  slug: runcomfy-com-plans-pricing
random_paper: 7
score:
  band: thin
  composite: 37.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 17.9
      score: 15.2
      weight: 0.15
    base: 38.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.74
  coverage:
    artifact_dirs: 14
    catalog_earned: 38.0
    catalog_earned_first_party: 8.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 39.0
    developer_ergonomics: 64.4
    discoverability: 60.7
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 37.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/runcomfy-com/runcomfy-com-2026-11-03T142531.png
security:
- kind: authentication
  name: RunComfy Authentication
  slug: runcomfy-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: RunComfy Domain Security
  slug: runcomfy-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: runcomfy-com
tags:
- Artificial Intelligence
- Cloud
- Image Generation
- Workflow Automation
- ComfyUI
website: https://runcomfy.com/
---
