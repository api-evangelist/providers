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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://corca.io
- group: docs
  title: ''
  type: Documentation
  url: https://corca.app/doc
- group: start
  title: ''
  type: GettingStarted
  url: https://corca.app/getting-started
- group: commercial
  title: ''
  type: TermsOfService
  url: https://corca.app/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://corca.app/privacy
- group: company
  title: ''
  type: Twitter
  url: https://x.com/Corca_math
- group: company
  title: ''
  type: Bluesky
  url: https://bsky.app/profile/corca.io
- group: auth
  href: https://artifacts.apis.io/corca/security/corca-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/corca-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/corca/terms/corca-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/corca-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/corca/privacy/corca-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/corca-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/corca/eligibility/corca-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/corca-eligibility.yml
created: '2026-07-17'
description: Corca is an AI-native, collaborative workspace for mathematics — a browser-based editor that lets people write math naturally (without special syntax), run calculations in real time, and collaborate the way teams do in Figma or Google Docs. Typing keywords like "sum" or "integral" surfaces the right symbols and functions, documents import from and export to LaTeX, and built-in AI helps solve problems, manipulate expressions, and generate code without switching tools. It is used for lab research, lecture creation, team knowledge bases, and publishing academic work. Founded in 2023 and based in New York, Corca raised a $7.8M round (led by NEA, with Bloomberg Beta, NVIDIA's NVentures, Daft Capital, Slow Ventures, Liquid 2, Path Ventures, and Mana Ventures). The product is a consumer/team SaaS application; no public developer API, SDK, or OpenAPI surface is published as of this profile.
image: https://corca.app/corca-og.png
layout: provider
modified: '2026-07-18'
name: Corca
nav: Providers
network: true
overview: 'Corca is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Mathematics, Collaboration, Productivity, and LaTeX.


  Corca''s developer surface includes documentation, getting-started guide, and 9 more developer resources.'
random_paper: 0
score:
  band: emerging
  composite: 13.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 18.4
      score: 10.0
      weight: 0.15
    base: 14.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.28
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 13.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/corca/corca-2026-07-25T210419.png
security:
- kind: domain-security
  name: Corca Domain Security
  slug: corca-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: corca
tags:
- Company
- Mathematics
- Collaboration
- Productivity
- LaTeX
- Editor
- Artificial Intelligence
- Research
- Education
website: https://corca.io
---
