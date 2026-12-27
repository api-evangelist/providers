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
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/cnote/hosts/cnote-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cnote-hosts.yml
- group: other
  href: https://artifacts.apis.io/cnote/vendors/cnote-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cnote-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mycnote.com/tos/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mycnote.com/privacy/
- group: start
  title: ''
  type: Login
  url: https://secure.mycnote.com/login
- group: company
  title: ''
  type: Blog
  url: https://www.mycnote.com/blog/
- group: auth
  href: https://artifacts.apis.io/cnote/security/cnote-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cnote-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.mycnote.com
- group: commercial
  href: https://artifacts.apis.io/cnote/terms/cnote-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cnote-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cnote/privacy/cnote-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cnote-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cnote/eligibility/cnote-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cnote-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cnote/ai-preferences/cnote-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cnote-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cnote/data-license/cnote-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cnote-data-license.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.mycnote.com
  - status: 403
    url: https://equityzen.com/company/cnote
  reason: no-developer-program
  state: none
created: '2026-10-09'
description: CNote is a cash and fixed‑income platform that helps institutions and individuals achieve competitive returns while preserving capital and strengthening communities nationwide. It connects investors with mission‑driven financial institutions such as CDFIs, MDIs, and LIDs, offering insured cash‑management products and impact‑focused fixed‑income solutions.
image: https://www.mycnote.com/wp-content/uploads/2024/12/CNote-Impact-Investing-made-easy.png
layout: provider
modified: '2026-10-09'
name: Cnote
nav: Providers
network: true
overview: 'Cnote is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Impact Investing, Cash Management, Fixed Income, and Community Development.


  Cnote''s developer surface includes engineering blog and 12 more developer resources.'
random_paper: 17
score:
  band: emerging
  composite: 13.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 13.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.98
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 13.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cnote/cnote-2026-11-03T124645.png
security:
- kind: domain-security
  name: Cnote Domain Security
  slug: cnote-domain-security
  summary_line: TLSv1.3 · DMARC
slug: cnote
tags:
- Finance
- Impact Investing
- Cash Management
- Fixed Income
- Community Development
website: https://www.mycnote.com
---
