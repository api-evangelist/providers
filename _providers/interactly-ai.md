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
  band: agent-aware
  dimensions:
    agent_card: conformant
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
  score: 28.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Interactly API provides endpoints for voice and messaging automation in healthcare. Documentation is available at the Interactly docs site.
  name: Interactly API
  slug: interactly-api
artifact_total: 4
asyncapis:
- description: ''
  name: Interactly Ai Webhooks
  slug: interactly-ai-webhooks
common:
- group: design
  href: https://artifacts.apis.io/interactly-ai/asyncapi/interactly-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/interactly-ai-webhooks.yml
- group: operate
  href: https://artifacts.apis.io/interactly-ai/changelog/interactly-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/interactly-ai-changelog.yml
- group: auth
  href: https://artifacts.apis.io/interactly-ai/authentication/interactly-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/interactly-ai-authentication.yml
- group: agent
  href: https://artifacts.apis.io/interactly-ai/llms/interactly-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/interactly-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/interactly-ai/a2a/interactly-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/interactly-ai-a2a.yml
- group: other
  href: https://artifacts.apis.io/interactly-ai/hosts/interactly-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/interactly-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/interactly-ai/vendors/interactly-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/interactly-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/interactly-ai/packages/interactly-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/interactly-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/interactly-ai/packages/interactly-ai-packages.yml
  title: ''
  type: Packages
  url: packages/interactly-ai-packages.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.interactly.ai/changelog/release-notes
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.interactly.ai/quickstart/dashboard
- group: docs
  title: ''
  type: Documentation
  url: https://docs.interactly.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.interactly.ai/api-reference/api-keys
- group: auth
  href: https://artifacts.apis.io/interactly-ai/security/interactly-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/interactly-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.interactly.ai/
- group: company
  title: ''
  type: Blog
  url: https://www.interactly.ai/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.interactly.ai/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.interactly.ai/terms-of-use
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.interactly.ai/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.interactly.ai/.well-known/skills/index.json
coverage:
  checked: '2026-12-04'
  detail: Docs are provided as markdown pages but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contract was found.
  evidence:
  - status: 200
    url: https://docs.interactly.ai/api-reference/api-keys.md
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-04'
description: Interactly AI provides an AI‑powered voice and messaging platform for healthcare organizations, automating patient outreach, appointment scheduling, prior‑authorization requests, and other high‑volume interactions across voice, SMS, chat, email and fax. The platform includes built‑in HIPAA‑compliant guardrails, outcome‑based pricing, and a sandbox for workflow simulation, helping providers improve care coordination, reduce administrative burden, and increase revenue.
image: https://cdn.prod.website-files.com/67c54f71162a72e8f10ecb6d/6a685538bea1383ff744213e_212f08a1be61d2ac81788cd04690e37e_home-img.webp
layout: provider
modified: '2026-12-04'
name: Interactly AI
nav: Providers
network: true
overview: 'Interactly AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Healthcare, Artificial Intelligence, Voice, Automation, and HIPAA.


  The Interactly AI catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Interactly AI''s developer surface includes changelog, authentication, getting-started guide, documentation, API reference, engineering blog, and 14 more developer resources.'
random_paper: 14
score:
  band: thin
  composite: 33.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 12.1
      score: 12.4
      weight: 0.15
    base: 33.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.43
  coverage:
    artifact_dirs: 15
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 39.0
    developer_ergonomics: 55.1
    discoverability: 64.3
    operational_transparency: 21.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/interactly-ai/interactly-ai-2026-12-08T220932.png
security:
- kind: authentication
  name: Interactly AI Authentication
  slug: interactly-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Interactly AI Domain Security
  slug: interactly-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: interactly-ai
tags:
- Healthcare
- Artificial Intelligence
- Voice
- Automation
- HIPAA
website: https://www.interactly.ai/
---
