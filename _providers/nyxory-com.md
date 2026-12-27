---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Nyxory API provides AI‑powered platform endpoints as documented.
  name: Nyxory API
  slug: nyxory-api
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/nyxory-com/plans/nyxory-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nyxory-com-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://nyxory.com/trust
- group: auth
  href: https://artifacts.apis.io/nyxory-com/authentication/nyxory-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nyxory-com-authentication.yml
- group: agent
  href: https://artifacts.apis.io/nyxory-com/llms/nyxory-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nyxory-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/nyxory-com/well-known/nyxory-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nyxory-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/nyxory-com/hosts/nyxory-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nyxory-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nyxory.com/terms
- group: auth
  title: ''
  type: Security
  url: https://nyxory.com/security
- group: start
  title: ''
  type: GettingStarted
  url: https://nyxory.com/docs/getting-started/how-to-use-these-docs
- group: auth
  href: https://artifacts.apis.io/nyxory-com/security/nyxory-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/nyxory-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/nyxory-com/security/nyxory-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/nyxory-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/nyxory-com/security/nyxory-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nyxory-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nyxory.com/
- group: docs
  title: ''
  type: Documentation
  url: https://nyxory.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://nyxory.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nyxory.com/privacy
coverage:
  checked: '2026-11-20'
  detail: Documentation is available at https://nyxory.com/docs but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found.
  evidence:
  - status: 200
    url: https://nyxory.com/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-20'
description: Nyxory provides an AI‑powered platform that lets companies build software agents and applications in days. Operating on European infrastructure, it offers managed hosting, secure secret storage, automated deployment, and a marketplace of agents. The service emphasizes data residency, compliance, and low‑cost scaling for enterprises and agencies.
image: https://nyxory.com/og-image-v4.png
layout: provider
modified: '2026-11-20'
name: Nyxory
nav: Providers
network: true
overview: 'Nyxory is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Platform, Agents, European Infrastructure, and Compliance.


  The Nyxory catalog on APIs.io includes 1 Spectral governance ruleset.


  Nyxory''s developer surface includes authentication, getting-started guide, documentation, pricing, and 12 more developer resources.'
plans:
- name: Nyxory Plans Pricing
  plan_count: 3
  slug: nyxory-com-plans-pricing
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 66
  extends:
  - spectral:oas
  name: Nyxory API Rules
  rule_count: 25
  severity_counts:
    error: 23
    hint: 0
    info: 1
    warn: 1
  slug: nyxory-com-rules
score:
  band: thin
  composite: 31.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.91
      facet: regulatory
      mean: 15.1
      score: 27.8
      weight: 0.15
    base: 29.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.03
  coverage:
    artifact_dirs: 16
    catalog_earned: 48.5
    catalog_earned_first_party: 12.0
    catalog_gap: 66.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 64.3
    operational_transparency: 9.5
  previous_composite: 31.0
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Nyxory Authentication
  slug: nyxory-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Nyxory Domain Security
  slug: nyxory-com-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Nyxory Vulnerability Disclosure
  slug: nyxory-com-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Nyxory Trust Center
  slug: nyxory-com-trust-center
  summary_line: SOC 2, ISO 27001
slug: nyxory-com
tags:
- Artificial Intelligence
- Platform
- Agents
- European Infrastructure
- Compliance
website: https://nyxory.com/
---
