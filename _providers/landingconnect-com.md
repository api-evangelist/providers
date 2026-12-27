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
api_count: 1
apis:
- description: API for LandingConnect platform, documented at the developer docs.
  name: LandingConnect API
  slug: landingconnect-api
artifact_total: 2
common:
- group: design
  href: https://artifacts.apis.io/landingconnect-com/conformance/landingconnect-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/landingconnect-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/landingconnect-com/llms/landingconnect-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/landingconnect-com-llms.txt
- group: other
  href: https://artifacts.apis.io/landingconnect-com/hosts/landingconnect-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/landingconnect-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://landingconnect.com/terms
- group: operate
  title: ''
  type: Support
  url: https://app.landingconnect.com/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://landingconnect.com/privacy
- group: auth
  href: https://artifacts.apis.io/landingconnect-com/security/landingconnect-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/landingconnect-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://landingconnect.com/
- group: docs
  title: ''
  type: Documentation
  url: https://landingconnect.com/docs
created: '2026-11-14'
description: LandingConnect turns a site you build with Claude into a live web page in seconds. It offers free subdomains, custom domains with automatic SSL, instant updates, rollback, and built-in SEO guidance. Users can deploy their Claude‑generated sites quickly, manage them via a dashboard, and view examples of live sites hosted on landingconnect.com.
image: https://landingconnect.com/og-image.png
layout: provider
modified: '2026-11-14'
name: LandingConnect
nav: Providers
network: true
overview: 'LandingConnect is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Website Builder, No-Code, Hosting, and Claude.


  LandingConnect''s developer surface includes support, documentation, and 7 more developer resources.'
random_paper: 3
score:
  band: emerging
  composite: 14.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 14.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.54
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 14.5
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/landingconnect-com/landingconnect-com-2026-12-08T223908.png
security:
- kind: domain-security
  name: LandingConnect Domain Security
  slug: landingconnect-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: landingconnect-com
tags:
- Artificial Intelligence
- Website Builder
- No-Code
- Hosting
- Claude
- Landing Connect
website: https://landingconnect.com/
---
