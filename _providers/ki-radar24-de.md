---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/ki-radar24-de/security/ki-radar24-de-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/ki-radar24-de-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/ki-radar24-de/llms/ki-radar24-de-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ki-radar24-de-llms.txt
- group: auth
  href: https://artifacts.apis.io/ki-radar24-de/well-known/ki-radar24-de-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ki-radar24-de-security.txt
- group: agent
  href: https://artifacts.apis.io/ki-radar24-de/well-known/ki-radar24-de-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ki-radar24-de-well-known.yml
- group: other
  href: https://artifacts.apis.io/ki-radar24-de/hosts/ki-radar24-de-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ki-radar24-de-hosts.yml
- group: start
  title: ''
  type: Sandbox
  url: https://ki-radar24.de/inserat/playground/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ki-radar24.de/datenschutz/
- group: company
  title: ''
  type: Blog
  url: https://ki-radar24.de/blog/
- group: auth
  href: https://artifacts.apis.io/ki-radar24-de/security/ki-radar24-de-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ki-radar24-de-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ki-radar24-de/security/ki-radar24-de-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ki-radar24-de-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ki-radar24.de/
coverage:
  checked: '2026-11-13'
  detail: No public API documentation or machine‑readable contract was found for ki‑radar24‑de.
  evidence:
  - status: 0
    url: https://api.ki-radar24.de/
  reason: no-developer-program
  state: none
created: '2026-11-13'
description: KIRadar24 is a German directory platform that lists AI tools, AI companies, and AI freelancers. It offers a searchable catalog, partner program, and various services for AI professionals and businesses. The site provides listings, news, and a marketplace for AI-related offerings, aiming to connect users with AI solutions and experts.
image: https://ki-radar24.de/images/icon-512.png
layout: provider
modified: '2026-11-13'
name: KIRadar24
nav: Providers
network: true
overview: 'KIRadar24 is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Directory, Marketplace, German, and Platform.


  KIRadar24''s developer surface includes sandbox, engineering blog, and 9 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 11.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.04
      facet: regulatory
      mean: 15.1
      score: 14.8
      weight: 0.15
    base: 11.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.36
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 66.1
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ki-radar24-de/ki-radar24-de-2026-12-08T222727.png
security:
- kind: domain-security
  name: KIRadar24 Domain Security
  slug: ki-radar24-de-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: KIRadar24 Vulnerability Disclosure
  slug: ki-radar24-de-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: ki-radar24-de
tags:
- Artificial Intelligence
- Directory
- Marketplace
- German
- Platform
website: https://ki-radar24.de/
---
