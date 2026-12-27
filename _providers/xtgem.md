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
- group: company
  title: ''
  type: Website
  url: https://xtgem.com
- group: docs
  title: ''
  type: Documentation
  url: http://syntax.xtgem.com/manual/xtgem
- group: operate
  title: ''
  type: Support
  url: http://forum.xtgem.com/
- group: start
  title: ''
  type: Login
  url: https://xtgem.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://xtgem.com/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://xtgem.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/XtGem
- group: agent
  href: https://artifacts.apis.io/xtgem/llms/xtgem-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/xtgem-llms.txt
- group: auth
  href: https://artifacts.apis.io/xtgem/security/xtgem-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/xtgem-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/xtgem/terms/xtgem-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/xtgem-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/xtgem/privacy/xtgem-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/xtgem-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/xtgem/eligibility/xtgem-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/xtgem-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/xtgem/data-license/xtgem-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/xtgem-data-license.yml
created: '2026-07-17'
description: XtGem is a visual mobile website builder operated by UAB XtGem of Vilnius, Lithuania, letting anyone build and host mobile sites on *.xtgem.com subdomains (10 million+ sites hosted) with a drag-and-drop builder, file hosting, community blocks (forums, blogs, guestbooks), and the XtScript templating language. XtGem publishes no public developer API, webhooks, or SDKs; its GitHub organization ships the open-source XtFramework PHP framework.
image: https://avatars.githubusercontent.com/u/827126?v=4
layout: provider
modified: '2026-07-21'
name: XtGem
nav: Providers
network: true
overview: 'XtGem is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Website Builder, Mobile, Hosting, and Templates.


  XtGem''s developer surface includes documentation, support, and 11 more developer resources.'
random_paper: 29
score:
  band: emerging
  composite: 16.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 17.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.05
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - lithuania
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 16.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/xtgem/xtgem-2026-09-02T171158.png
security:
- kind: domain-security
  name: XtGem Domain Security
  slug: xtgem-domain-security
  summary_line: TLSv1.3 · DMARC
slug: xtgem
tags:
- Company
- Website Builder
- Mobile
- Hosting
- Templates
- No-Code
- Lithuania
website: https://xtgem.com
---
