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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  title: ''
  type: Compliance
  url: https://security.solvatechnology.com/
- group: agent
  href: https://artifacts.apis.io/solva/well-known/solva-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/solva-well-known.yml
- group: other
  href: https://artifacts.apis.io/solva/hosts/solva-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/solva-hosts.yml
- group: other
  href: https://artifacts.apis.io/solva/vendors/solva-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/solva-vendors.yml
- group: auth
  href: https://artifacts.apis.io/solva/security/solva-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/solva-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/solva/security/solva-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/solva-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://solvatechnology.com
- group: company
  title: ''
  type: Blog
  url: https://solvatechnology.com/news
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://solvatechnology.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://solvatechnology.com/terms
- group: operate
  title: ''
  type: Contact
  url: https://solvatechnology.com/contact
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/solvatechnology/
- group: other
  title: ''
  type: DataResidency
  url: https://solvatechnology.com/security
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://solvatechnology.com/privacy-policy
coverage:
  checked: '2026-12-23'
  detail: Solva's site (home, security, about, careers, sitemap) offers only a "Talk to our team" sales contact and names no API, docs or developer portal; docs./developers./api. subdomains do not resolve and no contract was found on any owned host.
  evidence:
  - status: 200
    url: https://solvatechnology.com
  - status: 200
    url: https://solvatechnology.com/sitemap.xml
  - status: no-dns
    url: https://docs.solvatechnology.com/
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: 'Solva (Solva Technology Inc., New York) is a Y Combinator-backed insurtech building what it calls the AI full-stack insurer: a licensed risk infrastructure platform that lets businesses launch and run their own insurance programs for their customers and partners, with Solva handling licensing, compliance and operations. It publishes SOC 2 Type II, ISO 27001, HIPAA and GDPR compliance claims and a Trust Center, but no public developer program, API documentation or machine-readable API contract.'
image: https://cdn.prod.website-files.com/68855916edb385ebd3303144/688647b45632001a61c07142_solva-logo-wordmark.png
layout: provider
modified: '2026-12-23'
name: Solva
nav: Providers
network: true
overview: 'Solva is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Insurance, Insurtech, Embedded Insurance, and Artificial Intelligence.


  Solva''s developer surface includes engineering blog and 13 more developer resources.'
random_paper: 29
score:
  band: emerging
  composite: 11.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.39
      facet: regulatory
      mean: 16.6
      score: 19.2
      weight: 0.15
    base: 11.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.63
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 19.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Solva Domain Security
  slug: solva-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Solva Trust Center
  slug: solva-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, GDPR
slug: solva
tags:
- Company
- Insurance
- Insurtech
- Embedded Insurance
- Artificial Intelligence
- Risk Management
website: https://solvatechnology.com
---
