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
    agent_skills: documented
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
  score: 19.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/minutaia-com-br/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/minutaia-com-br/security/minutaia-com-br-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/minutaia-com-br-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/minutaia-com-br/llms/minutaia-com-br-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/minutaia-com-br-llms.txt
- group: auth
  href: https://artifacts.apis.io/minutaia-com-br/well-known/minutaia-com-br-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/minutaia-com-br-security.txt
- group: auth
  href: https://artifacts.apis.io/minutaia-com-br/well-known/minutaia-com-br-minutaia-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/minutaia-com-br-minutaia-security.txt
- group: agent
  href: https://artifacts.apis.io/minutaia-com-br/well-known/minutaia-com-br-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/minutaia-com-br-well-known.yml
- group: other
  href: https://artifacts.apis.io/minutaia-com-br/hosts/minutaia-com-br-hosts.yml
  title: ''
  type: Hosts
  url: hosts/minutaia-com-br-hosts.yml
- group: other
  href: https://artifacts.apis.io/minutaia-com-br/vendors/minutaia-com-br-vendors.yml
  title: ''
  type: Vendors
  url: vendors/minutaia-com-br-vendors.yml
- group: auth
  href: https://artifacts.apis.io/minutaia-com-br/security/minutaia-com-br-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/minutaia-com-br-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/minutaia-com-br/security/minutaia-com-br-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/minutaia-com-br-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://minutaia.com.br/
- group: company
  title: ''
  type: Blog
  url: https://www.minutaia.com.br/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.minutaia.com.br/termos-de-uso
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.minutaia.com.br/politica-de-privacidade
- group: start
  title: ''
  type: SignUp
  url: https://www.minutaia.com.br/register-minutaia
- group: commercial
  title: ''
  type: Pricing
  url: https://www.minutaia.com.br/home
coverage:
  checked: '2026-11-18'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract was found on any discovered host.
  evidence:
  - status: 404
    url: https://www.minutaia.com.br/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-18'
description: MinutaIA provides AI-powered legal document generation and analysis for Brazilian law firms and public institutions. Leveraging large language models, it creates petitions, sentences, and other legal texts while ensuring data privacy and compliance with LGPD. Over 100,000 users generate more than 50 million documents, with enterprise plans offering isolated infrastructure and strict encryption.
image: https://www.minutaia.com.br/opengraph-image?v=2026-09-11
layout: provider
modified: '2026-11-18'
name: MinutaIA
nav: Providers
network: true
overview: 'MinutaIA is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Legal Tech, Artificial Intelligence, Brazil, Software-as-a-Service, and Document Automation.


  MinutaIA''s developer surface includes engineering blog, signup flow, pricing, and 13 more developer resources.'
random_paper: 37
score:
  band: emerging
  composite: 18.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.73
      facet: regulatory
      mean: 15.1
      score: 26.6
      weight: 0.15
    base: 16.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.53
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 8.6
    discoverability: 66.1
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - brazil
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.5
  provenance:
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: MinutaIA Domain Security
  slug: minutaia-com-br-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: MinutaIA Vulnerability Disclosure
  slug: minutaia-com-br-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: minutaia-com-br
tags:
- Legal Tech
- Artificial Intelligence
- Brazil
- Software-as-a-Service
- Document Automation
- Company
website: https://minutaia.com.br/
---
