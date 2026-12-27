---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
  href: https://artifacts.apis.io/adludio/hosts/adludio-hosts.yml
  title: ''
  type: Hosts
  url: hosts/adludio-hosts.yml
- group: build
  href: https://artifacts.apis.io/adludio/packages/adludio-packages.yml
  title: ''
  type: SDKs
  url: packages/adludio-packages.yml
- group: start
  title: ''
  type: SignUp
  url: https://permate.com/auth/partner/sign-up
- group: auth
  href: https://artifacts.apis.io/adludio/security/adludio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/adludio-domain-security.yml
- group: build
  href: https://artifacts.apis.io/adludio/packages/adludio-packages.yml
  title: ''
  type: Packages
  url: packages/adludio-packages.yml
coverage:
  checked: '2026-08-12'
  detail: ADLUDIO LIMITED (UK company 08227542) went into administration on 2024-08-23 and into creditors voluntary liquidation on 2025-08-28; adludio.com now 301-redirects to permate.com, a different company, and no Adludio host or developer surface survives.
  evidence:
  - status: 301
    url: https://adludio.com/
  - status: 301
    url: https://adludio.com/openapi.json
  - status: 404
    url: https://adludio.webflow.io/
  - status: 200
    url: https://find-and-update.company-information.service.gov.uk/company/08227542/insolvency
  - status: 200
    url: https://registry.npmjs.org/-/v1/search?text=adludio
  reason: defunct
  state: none
created: '2026-07-17'
description: 'Adludio was an AI-powered interactive mobile advertising company founded in 2015 in London by Paul Coggins (originally Future Ad Labs). Its "Sensory Ad Science" platform built rich, interactive mobile ad units using touch, motion and haptic interaction, sold on a cost-per-engagement rather than CPM model, with brand clients including Nike, Microsoft, Coca-Cola and Estee Lauder. The company was backed by Balderton Capital. Adludio is now defunct: ADLUDIO LIMITED (UK company number 08227542) entered administration on 2024-08-23 and moved into creditors voluntary liquidation on 2025-08-28. The adludio.com domain 301-redirects to permate.com (an unrelated partnership-automation platform), no api/docs/developer subdomain resolves, and the residual adludio.webflow.io marketing mirror now returns 404. Adludio never published a public API, developer portal or machine-readable contract; the only surviving developer artifacts are four abandoned first-party npm packages under the @adludio
  scope (interactive ad-runtime building blocks, not API clients), none released since 2019.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/adludio.png
layout: provider
modified: '2026-09-15'
name: adludio
nav: Providers
network: true
overview: 'adludio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Advertising, AdTech, Mobile Advertising, and Marketing Technology.


  adludio''s developer surface includes signup flow and 4 more developer resources.'
random_paper: 18
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 0.0
    operational_transparency: 0.0
  lifecycle: defunct
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: no_resolvable_host
  previous_composite: 0.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/adludio/adludio-2026-07-25T181639.png
security:
- kind: domain-security
  name: adludio Domain Security
  slug: adludio-domain-security
  summary_line: TLSv1.3
slug: adludio
tags:
- Company
- Advertising
- AdTech
- Mobile Advertising
- Marketing Technology
- Interactive Advertising
- Creative
- Defunct
---
