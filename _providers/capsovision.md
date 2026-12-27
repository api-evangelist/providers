---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/capsovision/plans/capsovision-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/capsovision-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/capsovision/rate-limits/capsovision-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/capsovision-rate-limits.yml
- group: company
  title: ''
  type: Website
  url: https://capsovision.com/
- group: start
  title: ''
  type: Login
  url: https://www.capsocloud.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://capsovision.com/privacy-policy/
- group: operate
  title: ''
  type: Support
  url: https://capsovision.com/contact/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/CapsoVision
- group: company
  title: ''
  type: Blog
  url: https://capsovision.com/news/
- group: build
  href: https://artifacts.apis.io/capsovision/packages/capsovision-packages.yml
  title: ''
  type: Packages
  url: packages/capsovision-packages.yml
- group: agent
  href: https://artifacts.apis.io/capsovision/llms/capsovision-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/capsovision-llms.txt
- group: auth
  href: https://artifacts.apis.io/capsovision/security/capsovision-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/capsovision-domain-security.yml
- group: other
  href: https://artifacts.apis.io/capsovision/privacy/capsovision-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/capsovision-privacy-policy.yml
coverage:
  checked: '2026-08-10'
  detail: CapsoVision ships clinical software (CapsoCloud/CapsoView) but no developer program of any kind - the api., developer., docs. and portal. subdomains do not resolve at all, its GitHub org returns an empty repository array, and the CapsoCloud app's own JSON backend at www.capsocloud.com/api/ answers "Resource Not Found" to every unauthenticated path while every other path (including every /.well-known/*) returns the same 13,322-byte AngularJS shell, so a 200 from that host is a soft-404 and there is no public API, spec, or reference to read.
  evidence:
  - status: 200
    url: https://www.capsocloud.com/openapi.json
  - status: 404
    url: https://www.capsocloud.com/api-docs
  - status: 200
    url: https://www.capsocloud.com/.well-known/agent-card.json
  - status: 200
    url: https://www.capsocloud.com/graphql
  - status: 200
    url: https://api.github.com/orgs/CapsoVision/repos
  - status: 202
    url: https://capsovision.com/robots.txt
  - status: 403
    url: https://investors.capsovision.com/
  reason: no-developer-program
  state: none
created: '2026-08-09'
description: 'CapsoVision, Inc. (Nasdaq: CV) is a commercial-stage medical technology company headquartered in Saratoga, California that develops advanced imaging and artificial-intelligence technologies for gastrointestinal disease detection and screening. Its CapsoCam Plus single-use capsule endoscope captures a 360-degree panoramic view of the small-bowel mucosa without external receiver equipment, and is paired with CapsoCloud, an account-gated cloud application, and CapsoView review software for physician image review and reporting. A next-generation CapsoCam Colon system is in development. CapsoVision publishes no public developer program, API reference, or machine-readable specification; CapsoCloud is an end-user clinical web and mobile application whose JSON backend is private to the product.'
image: https://mma.prnewswire.com/media/2593739/CapsoVision_Logo_horizontal_with_tagline_Logo.jpg
layout: provider
modified: '2026-08-10'
name: CapsoVision
nav: Providers
network: true
overview: 'CapsoVision is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Medical Devices, Healthcare, Capsule Endoscopy, and Gastroenterology.


  CapsoVision''s developer surface includes support, engineering blog, and 10 more developer resources.'
plans:
- name: CapsoVision Plans Pricing
  plan_count: 0
  slug: capsovision-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 0
  name: CapsoVision Rate Limits
  slug: capsovision-rate-limits
score:
  band: minimal
  composite: 6.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.56
      facet: regulatory
      mean: 12.1
      score: 1.7
      weight: 0.15
    base: 8.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.86
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 6.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/capsovision/capsovision-2026-09-02T145013.png
security:
- kind: domain-security
  name: CapsoVision Domain Security
  slug: capsovision-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: capsovision
tags:
- Company
- Medical Devices
- Healthcare
- Capsule Endoscopy
- Gastroenterology
- Medical Imaging
- Artificial Intelligence
- Cloud Software
website: https://capsovision.com/
---
