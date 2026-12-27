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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: FaviconTools provides API for favicon generation and management.
  name: FaviconTools API
  slug: favicontools-api
artifact_total: 3
common:
- group: auth
  title: ''
  type: Security
  url: https://favicontools.com/privacy
- group: agent
  href: https://artifacts.apis.io/favicontools-com/llms/favicontools-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/favicontools-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/favicontools-com/well-known/favicontools-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/favicontools-com-security.txt
- group: agent
  href: https://artifacts.apis.io/favicontools-com/well-known/favicontools-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/favicontools-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/favicontools-com/hosts/favicontools-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/favicontools-com-hosts.yml
- group: company
  title: ''
  type: Blog
  url: https://favicontools.com/blog
- group: auth
  href: https://artifacts.apis.io/favicontools-com/security/favicontools-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/favicontools-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/favicontools-com/security/favicontools-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/favicontools-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://favicontools.com/
- group: operate
  title: ''
  type: Support
  url: https://favicontools.com/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://favicontools.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://favicontools.com/terms
coverage:
  checked: '2026-11-07'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found despite probing documented API reference pages.
  evidence:
  - status: 404
    url: https://favicontools.com/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-07'
description: Favicon Tools is a free, browser‑based favicon generator that creates complete icon kits for websites and progressive web apps. It converts a single source image into multi‑resolution favicon.ico, Apple Touch Icons, Android icons, maskable icons, a manifest.json and an OpenGraph preview, all downloadable as a zip. The tool also offers a verification service to audit existing sites for missing or outdated favicons. Built and maintained by indie developer Mike Carter, the service aims to eliminate the repetitive manual work of creating and testing favicons across platforms.
image: https://favicontools.com/opengraph-image
layout: provider
modified: '2026-11-07'
name: FaviconTools
nav: Providers
network: true
overview: 'FaviconTools is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Favicon, Icon, Generator, and Free.


  FaviconTools'' developer surface includes engineering blog, support, and 10 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 13.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.68
      facet: regulatory
      mean: 15.1
      score: 19.6
      weight: 0.15
    base: 12.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.32
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 66.1
    operational_transparency: 9.5
  previous_composite: 13.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: FaviconTools Domain Security
  slug: favicontools-com-domain-security
  summary_line: TLSv1.3
- kind: vulnerability-disclosure
  name: FaviconTools Vulnerability Disclosure
  slug: favicontools-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: favicontools-com
tags:
- Favicon
- Icon
- Generator
- Free
website: https://favicontools.com/
---
