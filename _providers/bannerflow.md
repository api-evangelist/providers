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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/bannerflow/llms/bannerflow-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bannerflow-llms.txt
- group: auth
  href: https://artifacts.apis.io/bannerflow/well-known/bannerflow-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bannerflow-support-security.txt
- group: agent
  href: https://artifacts.apis.io/bannerflow/well-known/bannerflow-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bannerflow-well-known.yml
- group: other
  href: https://artifacts.apis.io/bannerflow/hosts/bannerflow-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bannerflow-hosts.yml
- group: other
  href: https://artifacts.apis.io/bannerflow/vendors/bannerflow-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bannerflow-vendors.yml
- group: build
  href: https://artifacts.apis.io/bannerflow/packages/bannerflow-packages.yml
  title: ''
  type: SDKs
  url: packages/bannerflow-packages.yml
- group: build
  href: https://artifacts.apis.io/bannerflow/packages/bannerflow-packages.yml
  title: ''
  type: Packages
  url: packages/bannerflow-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bannerflow.com/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://support.bannerflow.com/en/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bannerflow.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://www.bannerflow.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Bannerflow
- group: auth
  href: https://artifacts.apis.io/bannerflow/security/bannerflow-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bannerflow-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bannerflow.com/
- group: commercial
  href: https://artifacts.apis.io/bannerflow/terms/bannerflow-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bannerflow-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bannerflow/privacy/bannerflow-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bannerflow-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bannerflow/eligibility/bannerflow-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bannerflow-eligibility.yml
coverage:
  checked: '2026-10-15'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract found at known API hosts.
  evidence:
  - status: 404
    url: https://api.bannerflow.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-15'
description: Bannerflow provides a creative automation platform that enables marketers and agencies to design, produce, and scale digital ads across multiple channels. The solution supports dynamic creative optimization, localization, real‑time campaign management, and integration with data feeds, helping brands launch personalized creatives faster and improve performance. Bannerflow serves industries such as retail, finance, travel, telecom, entertainment, and iGaming, offering tools for both in‑house teams and agencies.
image: https://www.bannerflow.com/hubfs/Featured%20image_Bannerflow.webp
layout: provider
modified: '2026-10-15'
name: Bannerflow
nav: Providers
network: true
overview: 'Bannerflow is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Creative Automation, Ad Production, Dynamic Creative Optimization, Localization, and Real‑time Campaign Management.


  Bannerflow''s developer surface includes support, engineering blog, and 15 more developer resources.'
random_paper: 30
score:
  band: emerging
  composite: 17.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 16.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.15
  coverage:
    artifact_dirs: 13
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
    developer_ergonomics: 14.0
    discoverability: 66.1
    operational_transparency: 14.3
  previous_composite: 17.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bannerflow/bannerflow-2026-11-03T121547.png
security:
- kind: domain-security
  name: Bannerflow Domain Security
  slug: bannerflow-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: bannerflow
tags:
- Creative Automation
- Ad Production
- Dynamic Creative Optimization
- Localization
- Real‑time Campaign Management
- Marketing Technology
website: https://bannerflow.com/
---
