---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Hubble's unified medical records retrieval API, which the provider describes as exposing patient-mediated access to applications and AI agents through one API with webhooks for status updates, returni
  name: Hubble Medical Records Retrieval API
  slug: hubble-medical-records-retrieval-api
artifact_total: 5
common:
- group: start
  href: https://artifacts.apis.io/hubble-ai/sandbox/hubble-ai-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/hubble-ai-sandbox.yml
- group: auth
  title: ''
  type: Compliance
  url: https://hubble.ai/security
- group: design
  href: https://artifacts.apis.io/hubble-ai/lifecycle/hubble-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/hubble-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/hubble-ai/conformance/hubble-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hubble-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/hubble-ai/llms/hubble-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hubble-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/hubble-ai/well-known/hubble-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hubble-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/hubble-ai/hosts/hubble-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hubble-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/hubble-ai/integrations/hubble-ai-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/hubble-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/hubble-ai/vendors/hubble-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hubble-ai-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://hubble.ai/
- group: start
  title: ''
  type: Portal
  url: https://portal.hubble.ai/
- group: start
  title: ''
  type: Login
  url: https://portal.hubble.ai/
- group: company
  title: ''
  type: Blog
  url: https://hubble.ai/blog
- group: auth
  title: ''
  type: Security
  url: https://hubble.ai/security
- group: operate
  title: ''
  type: StatusPage
  url: https://status.hubble.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://portal.hubble.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hubble.ai/privacy
- group: agent
  title: ''
  type: LLMsTxt
  url: https://hubble.ai/llms.txt
- group: auth
  href: https://artifacts.apis.io/hubble-ai/security/hubble-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/hubble-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/hubble-ai/security/hubble-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hubble-ai-domain-security.yml
coverage:
  checked: '2026-12-16'
  detail: Hubble markets a single medical records retrieval API with webhooks and a free sandbox, but the API reference and sandbox live inside portal.hubble.ai, which 307-redirects to a WorkOS AuthKit sign-in; no OpenAPI, AsyncAPI, GraphQL or MCP contract is published on hubble.ai, portal.hubble.ai or status.hubble.ai, api.hubble.ai and docs.hubble.ai do not resolve, and the hubble-ai GitHub account has no public repositories.
  evidence:
  - status: 200
    url: https://hubble.ai/solutions/medical-records-api
  - status: 200
    url: https://hubble.ai/llms.txt
  - status: 307
    url: https://portal.hubble.ai/
  - status: 307
    url: https://portal.hubble.ai/sandbox
  - status: 0
    url: https://api.hubble.ai/
  - status: 0
    url: https://docs.hubble.ai/
  reason: customer-only-docs
  state: gated
created: '2026-12-16'
description: Hubble (Hubble AI Corporation) is a Y Combinator-backed healthcare data platform for AI-native medical record retrieval. Built on patient-mediated access, it pulls a more complete patient record from EHRs (Epic, Oracle Health/Cerner, athenahealth), payers and HIE networks, sending voice and browser agents to the long tail of provider offices, and returns one normalized record where every value is traceable to its source. It is exposed to applications and AI agents through a medical records retrieval API with webhooks and a developer portal, serving legal, insurance, clinical trials, consumer health and care delivery teams. Founded in 2026.
image: https://hubble.ai/og-image.png
layout: provider
modified: '2026-12-16'
name: Hubble
nav: Providers
network: true
overview: 'Hubble is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Medical Records, Health Data, and Electronic Health Records.


  Hubble''s developer surface includes sandbox, developer portal, engineering blog, and 17 more developer resources.'
plans:
- name: Hubble Plans Pricing
  plan_count: 0
  slug: hubble-ai-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 0
  name: Hubble Rate Limits
  slug: hubble-ai-rate-limits
score:
  band: thin
  composite: 28.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.94
      facet: regulatory
      mean: 12.1
      score: 31.7
      weight: 0.15
    base: 25.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.31
  coverage:
    artifact_dirs: 14
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 4.1
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 64.3
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.2
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 31.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Hubble Domain Security
  slug: hubble-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Hubble Trust Center
  slug: hubble-ai-trust-center
  summary_line: SOC 2, HIPAA
slug: hubble-ai
tags:
- Company
- Healthcare
- Medical Records
- Health Data
- Electronic Health Records
- Patient Access
- HIPAA
- AI Agents
- Y Combinator
website: https://hubble.ai/
---
