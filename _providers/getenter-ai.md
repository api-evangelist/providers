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
api_count: 0
artifact_total: 2
common:
- group: auth
  title: ''
  type: Compliance
  url: https://getenter.ai/seguranca
- group: agent
  href: https://artifacts.apis.io/getenter-ai/llms/getenter-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getenter-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/getenter-ai/hosts/getenter-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getenter-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/getenter-ai/vendors/getenter-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/getenter-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getenter.ai/en/legal/terms-and-conditions
- group: operate
  title: ''
  type: StatusPage
  url: https://status.getenter.ai/
- group: auth
  title: ''
  type: Security
  url: https://getenter.ai/en/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getenter.ai/en/legal/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://getenter.ai/en/news
- group: docs
  title: ''
  type: Documentation
  url: https://dev.getenter.ai/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/getenter
- group: auth
  href: https://artifacts.apis.io/getenter-ai/security/getenter-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/getenter-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/getenter-ai/security/getenter-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getenter-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getenter.ai
- group: commercial
  href: https://artifacts.apis.io/getenter-ai/terms/getenter-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/getenter-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/getenter-ai/privacy/getenter-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/getenter-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/getenter-ai/compliance/getenter-ai-compliance.yml
  title: ''
  type: Attestations
  url: compliance/getenter-ai-compliance.yml
- group: other
  href: https://artifacts.apis.io/getenter-ai/eligibility/getenter-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/getenter-ai-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/getenter-ai/data-license/getenter-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/getenter-ai-data-license.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://getenter.ai
  reason: no-developer-program
  state: none
created: '2026-10-23'
description: Enter provides AI-powered agents that automate civil litigation processes for large Brazilian companies, reducing legal costs and improving case outcomes. Their platform reads documents, cross-references external evidence, detects fraud, and generates customized legal defenses, aiming to modernize the traditionally expensive legal workflow in Brazil.
image: https://cdn.prod.website-files.com/69d65bdd2f2eafaa072b250e/69f9fba11be2f9d7a3389c24_OpenGraph.png
layout: provider
modified: '2026-10-23'
name: Enter
nav: Providers
network: true
overview: 'Enter is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Litigation, Brazil, Legal Tech, and Enterprise.


  Enter''s developer surface includes documentation and 18 more developer resources.'
random_paper: 29
score:
  band: emerging
  composite: 19.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.81
      facet: regulatory
      mean: 15.1
      score: 20.5
      weight: 0.15
    base: 18.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.6
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 28.6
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
  previous_composite: 19.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/getenter-ai/getenter-ai-2026-11-03T132707.png
security:
- kind: domain-security
  name: Enter Domain Security
  slug: getenter-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Enter Trust Center
  slug: getenter-ai-trust-center
  summary_line: SOC 2, ISO 27001
slug: getenter-ai
tags:
- Artificial Intelligence
- Litigation
- Brazil
- Legal Tech
- Enterprise
website: https://getenter.ai
---
