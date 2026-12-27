---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Time Machine provides an API for its AI‑agent training platform.
  name: Time Machine API
  slug: time-machine-api
artifact_total: 4
common:
- group: auth
  title: ''
  type: Compliance
  url: https://timeml.ai/trust
- group: auth
  href: https://artifacts.apis.io/timeml-ai/security/timeml-ai-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/timeml-ai-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/timeml-ai/llms/timeml-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/timeml-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/timeml-ai/well-known/timeml-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/timeml-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/timeml-ai/hosts/timeml-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/timeml-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/timeml-ai/vendors/timeml-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/timeml-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://timeml.ai/terms-of-service.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://timeml.ai/privacy-policy.html
- group: auth
  href: https://artifacts.apis.io/timeml-ai/security/timeml-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/timeml-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/timeml-ai/security/timeml-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/timeml-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/timeml-ai/security/timeml-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/timeml-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://timeml.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://timeml.ai/ai-agent-training-api-mcp.html
- group: docs
  title: ''
  type: APIReference
  url: https://timeml.ai/ai-agent-training-api-mcp.html
- group: start
  title: ''
  type: GettingStarted
  url: https://timeml.ai/how-it-works.html
coverage:
  checked: '2026-11-26'
  detail: API endpoints require authentication token, returning 401 on unauthenticated GET.
  evidence:
  - status: 401
    url: https://api.timeml.ai/api
  reason: auth-required
  state: gated
created: '2026-11-26'
description: Time Machine provides an Organizational Learning Infrastructure that delivers automated-loop training to modern teams. It offers six training modalities, AI‑driven coaching from real customer calls, personalized follow‑up training, and enterprise SSO. The platform includes a REST API and MCP server for integration, and is SOC 2 Type II certified, helping companies continuously upskill staff while reducing management overhead.
image: https://timeml.ai/og-images/og-home.png
layout: provider
modified: '2026-11-26'
name: Time Machine
nav: Providers
network: true
overview: 'Time Machine is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Training, Organizational Learning, Software-as-a-Service, and Automation.


  Time Machine''s developer surface includes documentation, API reference, getting-started guide, and 12 more developer resources.'
random_paper: 15
score:
  band: emerging
  composite: 21.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.06
      facet: regulatory
      mean: 15.1
      score: 28.8
      weight: 0.15
    base: 19.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.26
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 64.3
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.3
  provenance:
    mcp: derived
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
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Time Machine Domain Security
  slug: timeml-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Time Machine Vulnerability Disclosure
  slug: timeml-ai-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Time Machine Trust Center
  slug: timeml-ai-trust-center
  summary_line: SOC 2, GDPR
slug: timeml-ai
tags:
- Artificial Intelligence
- Training
- Organizational Learning
- Software-as-a-Service
- Automation
website: https://timeml.ai/
---
