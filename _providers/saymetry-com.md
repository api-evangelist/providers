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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Saymetry provides AI visibility measurement services via its API.
  name: Saymetry API
  slug: saymetry-api
artifact_total: 3
common:
- group: operate
  href: https://artifacts.apis.io/saymetry-com/changelog/saymetry-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/saymetry-com-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://saymetry.com/trust
- group: design
  href: https://artifacts.apis.io/saymetry-com/conformance/saymetry-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/saymetry-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/saymetry-com/llms/saymetry-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/saymetry-com-llms.txt
- group: other
  href: https://artifacts.apis.io/saymetry-com/hosts/saymetry-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/saymetry-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/saymetry-com/vendors/saymetry-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/saymetry-com-vendors.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://saymetry.com/changelog
- group: auth
  href: https://artifacts.apis.io/saymetry-com/security/saymetry-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/saymetry-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/saymetry-com/security/saymetry-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/saymetry-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://saymetry.com/
- group: docs
  title: ''
  type: Documentation
  url: https://saymetry.com/developers
- group: docs
  title: ''
  type: APIReference
  url: https://saymetry.com/developers
- group: company
  title: ''
  type: Blog
  url: https://saymetry.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://saymetry.com/start
- group: commercial
  title: ''
  type: TermsOfService
  url: https://saymetry.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://saymetry.com/privacy
- group: operate
  title: ''
  type: Contact
  url: https://saymetry.com/contact
- group: auth
  href: https://artifacts.apis.io/saymetry-com/security/saymetry-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/saymetry-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://saymetry.com/
- group: docs
  title: ''
  type: Documentation
  url: https://saymetry.com/developers
- group: docs
  title: ''
  type: APIReference
  url: https://saymetry.com/developers
- group: company
  title: ''
  type: Blog
  url: https://saymetry.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://saymetry.com/start
- group: commercial
  title: ''
  type: TermsOfService
  url: https://saymetry.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://saymetry.com/privacy
- group: operate
  title: ''
  type: Contact
  url: https://saymetry.com/contact
coverage:
  checked: '2026-11-23'
  detail: Developers page loads a JavaScript SPA, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://saymetry.com/developers
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-23'
description: Saymetry provides AI visibility measurement services, helping businesses understand how AI assistants like ChatGPT, Claude, Gemini, and others represent them to potential customers. By scanning AI-generated answers across multiple engines, Saymetry delivers detailed reports, recommendations, and actionable plans to improve AI-driven perception. The company is operated by Blackwood Management LLC, based in Montebello, NY, and offers free scans, paid plans, and consulting services to enhance online presence and trust.
image: https://saymetry.com/opengraph-image
layout: provider
modified: '2026-11-23'
name: Saymetry
nav: Providers
network: true
overview: 'Saymetry is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Visibility, Measurements, Analytics, and Marketing.


  Saymetry''s developer surface includes changelog, documentation, API reference, engineering blog, pricing, and 21 more developer resources.'
random_paper: 18
score:
  band: emerging
  composite: 22.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.69
      facet: regulatory
      mean: 15.1
      score: 19.7
      weight: 0.15
    base: 21.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.54
  coverage:
    artifact_dirs: 12
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 64.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.5
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Saymetry Domain Security
  slug: saymetry-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Saymetry Trust Center
  slug: saymetry-com-trust-center
  summary_line: GDPR
slug: saymetry-com
tags:
- Artificial Intelligence
- Visibility
- Measurements
- Analytics
- Marketing
- Software-as-a-Service
website: https://saymetry.com/
---
