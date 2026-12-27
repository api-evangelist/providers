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
    consent_identity: signal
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 22.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/kvasir-legal/llms/kvasir-legal-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kvasir-legal-llms.txt
- group: agent
  href: https://artifacts.apis.io/kvasir-legal/well-known/kvasir-legal-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kvasir-legal-well-known.yml
- group: other
  href: https://artifacts.apis.io/kvasir-legal/hosts/kvasir-legal-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kvasir-legal-hosts.yml
- group: other
  href: https://artifacts.apis.io/kvasir-legal/vendors/kvasir-legal-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kvasir-legal-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://kvasir.legal/status
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kvasir.legal/datenschutz
- group: start
  title: ''
  type: Login
  url: https://kvasir.legal/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://kvasir.legal/developers
- group: docs
  title: ''
  type: APIReference
  url: https://kvasir.legal/developers/reference
- group: auth
  href: https://artifacts.apis.io/kvasir-legal/security/kvasir-legal-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/kvasir-legal-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/kvasir-legal/security/kvasir-legal-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kvasir-legal-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kvasir.legal/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 401
    url: https://kvasir.legal/mcp
  - status: 200
    url: https://kvasir.legal/
  reason: no-developer-program
  state: none
created: '2026-11-14'
description: kvasir.legal provides a European legal corpus for AI applications, offering searchable statutes, regulations, and case law across 18 jurisdictions. Users can query the data via a RESTful API without authentication, receiving citations and source references. The service aims to ensure AI-generated legal content is grounded in verified official texts, supporting compliance and trustworthy AI deployments.
image: https://kvasir.legal/static/img/og.png
layout: provider
modified: '2026-11-14'
name: kvasir.legal
nav: Providers
network: true
overview: 'kvasir.legal is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Legal AI, Legal Corpus, Law Firms, and Legal Departments.


  kvasir.legal''s developer surface includes API reference and 11 more developer resources.'
random_paper: 18
score:
  band: emerging
  composite: 15.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.31
      facet: regulatory
      mean: 15.1
      score: 17.2
      weight: 0.15
    base: 14.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.17
  coverage:
    artifact_dirs: 10
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 46.4
    operational_transparency: 14.3
  previous_composite: 15.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kvasir-legal/kvasir-legal-2026-12-08T223636.png
security:
- kind: domain-security
  name: kvasir.legal Domain Security
  slug: kvasir-legal-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: kvasir.legal Trust Center
  slug: kvasir-legal-trust-center
  summary_line: trust center published
slug: kvasir-legal
tags:
- Legal AI
- Legal Corpus
- Law Firms
- Legal Departments
website: https://kvasir.legal/
---
