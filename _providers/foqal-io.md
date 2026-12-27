---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    event_surface_described: documented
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 15.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Foqal's developer portal provides API documentation for its AI‑powered operations platform.
  name: Foqal API
  slug: foqal-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/foqal-io/plans/foqal-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/foqal-io-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.foqal.io/security
- group: agent
  href: https://artifacts.apis.io/foqal-io/llms/foqal-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/foqal-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/foqal-io/well-known/foqal-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/foqal-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/foqal-io/hosts/foqal-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/foqal-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/foqal-io/vendors/foqal-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/foqal-io-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://www.foqal.io/integrations/webhook
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.foqal.io/policies/terms-of-service
- group: operate
  title: ''
  type: StatusPage
  url: https://status.ext.foqal.io
- group: auth
  title: ''
  type: Security
  url: https://www.foqal.io/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.foqal.io/policies/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.foqal.io/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.foqal.io/newsroom
- group: company
  title: ''
  type: Blog
  url: https://www.foqal.io/blog
- group: docs
  title: ''
  type: Documentation
  url: https://developer.support.foqal.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/foqal
- group: auth
  href: https://artifacts.apis.io/foqal-io/security/foqal-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/foqal-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/foqal-io/security/foqal-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/foqal-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/foqal-io/security/foqal-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/foqal-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://foqal.io/
coverage:
  checked: '2026-11-08'
  detail: Developer portal provides HTML docs but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL specifications were found.
  evidence:
  - status: 200
    url: https://developer.support.foqal.io/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-08'
description: Foqal provides an AI‑powered operations platform that transforms internal workflows by automating ticket routing, Slack integration, and incident management. Leveraging large language models, Foqal surfaces work arriving in Slack, routes it to the right teams, and creates a searchable record, improving visibility and efficiency across IT and support functions.
layout: provider
modified: '2026-11-08'
name: Foqal
nav: Providers
network: true
overview: 'Foqal is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Operations Platform, Request Management, IT help desk, HR ops, and Customer Service.


  Foqal''s developer surface includes pricing, engineering blog, documentation, and 17 more developer resources.'
plans:
- name: Foqal Plans Pricing
  plan_count: 2
  slug: foqal-io-plans-pricing
random_paper: 32
score:
  band: thin
  composite: 27.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 15.1
      score: 33.1
      weight: 0.15
    base: 24.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.97
  coverage:
    artifact_dirs: 12
    catalog_earned: 38.0
    catalog_earned_first_party: 8.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 62.5
    operational_transparency: 35.7
  previous_composite: 27.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/foqal-io/foqal-io-2026-12-08T210409.png
security:
- kind: domain-security
  name: Foqal Domain Security
  slug: foqal-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Foqal Vulnerability Disclosure
  slug: foqal-io-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Foqal Trust Center
  slug: foqal-io-trust-center
  summary_line: SOC 2, HIPAA, GDPR
slug: foqal-io
tags:
- Operations Platform
- Request Management
- IT help desk
- HR ops
- Customer Service
- Slack Integration
- Microsoft Teams integration
- AI deflection
website: https://foqal.io/
---
