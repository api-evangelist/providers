---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
- description: Public API information is not publicly documented; the provider offers a web interface and pricing details but no machine‑readable specification.
  name: Memchats API
  slug: memchats-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/memchats-com/plans/memchats-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/memchats-com-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/memchats-com/changelog/memchats-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/memchats-com-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://memchats.com/es/seguridad
- group: design
  href: https://artifacts.apis.io/memchats-com/conformance/memchats-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/memchats-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/memchats-com/llms/memchats-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/memchats-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/memchats-com/well-known/memchats-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/memchats-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/memchats-com/hosts/memchats-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/memchats-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://memchats.com/es/terminos
- group: auth
  title: ''
  type: Security
  url: https://memchats.com/en/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://memchats.com/es/privacidad
- group: commercial
  title: ''
  type: Pricing
  url: https://memchats.com/en/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://memchats.com/es/press
- group: start
  title: ''
  type: Login
  url: https://memchats.com/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://memchats.com/en/changelog
- group: company
  title: ''
  type: Blog
  url: https://memchats.com/es/blog
- group: auth
  href: https://artifacts.apis.io/memchats-com/security/memchats-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/memchats-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/memchats-com/security/memchats-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/memchats-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/memchats-com/security/memchats-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/memchats-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://memchats.com/
coverage:
  checked: '2026-11-18'
  detail: Provider's website offers pricing but no public OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL specifications.
  evidence:
  - status: 200
    url: https://memchats.com/en/pricing
  - status: 200
    url: https://memchats.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-18'
description: Memchats is an AI‑powered messaging assistant that stores your conversation history with each contact and drafts exact messages for you to send. Data is hosted in Germany with GDPR‑by‑design safeguards, offering a free tier of five analyses per week and paid plans for higher usage. The service includes a 14‑day trial, easy cancellation, and transparent pricing, targeting individuals and teams seeking privacy‑focused communication tools.
image: https://memchats.com/es/opengraph-image
layout: provider
modified: '2026-11-18'
name: Memchats
nav: Providers
network: true
overview: 'Memchats is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Messaging, Privacy, Communications, and Software-as-a-Service.


  Memchats'' developer surface includes changelog, pricing, engineering blog, and 16 more developer resources.'
plans:
- name: Memchats Plans Pricing
  plan_count: 4
  slug: memchats-com-plans-pricing
random_paper: 14
score:
  band: thin
  composite: 30.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.85
      facet: regulatory
      mean: 15.1
      score: 34.1
      weight: 0.15
    base: 27.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.1
  coverage:
    artifact_dirs: 14
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 66.1
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.1
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/memchats-com/memchats-com-2026-12-08T230708.png
security:
- kind: domain-security
  name: Memchats Domain Security
  slug: memchats-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Memchats Vulnerability Disclosure
  slug: memchats-com-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Memchats Trust Center
  slug: memchats-com-trust-center
  summary_line: SOC 2
slug: memchats-com
tags:
- Artificial Intelligence
- Messaging
- Privacy
- Communications
- Software-as-a-Service
website: https://memchats.com/
---
