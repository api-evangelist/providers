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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/trueml/security/trueml-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/trueml-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/trueml/llms/trueml-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trueml-llms.txt
- group: agent
  href: https://artifacts.apis.io/trueml/well-known/trueml-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/trueml-well-known.yml
- group: other
  href: https://artifacts.apis.io/trueml/hosts/trueml-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/trueml-hosts.yml
- group: other
  href: https://artifacts.apis.io/trueml/vendors/trueml-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/trueml-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://trueml.co/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://trueml.co/privacy-policy/
- group: auth
  href: https://artifacts.apis.io/trueml/security/trueml-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/trueml-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/trueml/security/trueml-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trueml-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://trueml.co/
coverage:
  checked: '2026-12-23'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract was found on the provider’s API host.
  evidence:
  - status: 0
    url: https://api.trueml.co/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-23'
description: TrueML provides fintech solutions focused on debt collection and financial health, leveraging AI and data science to create consumer‑friendly, digital‑first tools. Their portfolio includes TrueAccord, a digital debt collection platform, and Retain, a SaaS communication tool for managing delinquent customer interactions. TrueML aims to improve customer experience in financial services while ensuring accessibility and compliance.
layout: provider
modified: '2026-12-23'
name: TrueML
nav: Providers
network: true
overview: TrueML is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Fintech, Debt Collection, Software-as-a-Service, Customer Experience, and Financial Services.
random_paper: 25
score:
  band: emerging
  composite: 11.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.84
      facet: regulatory
      mean: 15.1
      score: 27.4
      weight: 0.15
    base: 9.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.66
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 51.8
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: TrueML Domain Security
  slug: trueml-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: TrueML Vulnerability Disclosure
  slug: trueml-vulnerability-disclosure
  summary_line: no policy recorded
slug: trueml
tags:
- Fintech
- Debt Collection
- Software-as-a-Service
- Customer Experience
- Financial Services
website: https://trueml.co/
---
