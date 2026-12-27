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
- group: agent
  href: https://artifacts.apis.io/zenvia/llms/zenvia-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zenvia-llms.txt
- group: other
  href: https://artifacts.apis.io/zenvia/hosts/zenvia-hosts.yml
  title: ''
  type: Hosts
  url: hosts/zenvia-hosts.yml
- group: other
  href: https://artifacts.apis.io/zenvia/vendors/zenvia-vendors.yml
  title: ''
  type: Vendors
  url: vendors/zenvia-vendors.yml
- group: build
  href: https://artifacts.apis.io/zenvia/packages/zenvia-packages.yml
  title: ''
  type: SDKs
  url: packages/zenvia-packages.yml
- group: build
  href: https://artifacts.apis.io/zenvia/packages/zenvia-packages.yml
  title: ''
  type: Packages
  url: packages/zenvia-packages.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.zenvia.com/
- group: operate
  title: ''
  type: Support
  url: https://support.zenvia.com/Account/Login?ReturnUrl=%2f
- group: operate
  title: ''
  type: StatusPage
  url: https://status.zenvia.com/
- group: company
  title: ''
  type: Blog
  url: https://zenvia.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/zenvia
- group: auth
  href: https://artifacts.apis.io/zenvia/security/zenvia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zenvia-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.zenvia.com
- group: other
  href: https://artifacts.apis.io/zenvia/compliance/zenvia-compliance.yml
  title: ''
  type: Attestations
  url: compliance/zenvia-compliance.yml
coverage:
  checked: '2026-10-14'
  detail: No OpenAPI, AsyncAPI, GraphQL or other machine-readable contract was found on the API host.
  evidence:
  - status: 404
    url: https://api.zenvia.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-14'
description: Zenvia provides a cloud communications platform that enables businesses to engage customers through messaging, voice, and chatbot solutions powered by AI. Their suite includes WhatsApp, SMS, voice calls, and omnichannel automation, offering APIs for CX, marketing, and support. Founded in Brazil, Zenvia serves global enterprises with scalable, secure, and programmable communication services.
image: https://zenvia.com/wp-content/uploads/2022/12/zenvia.jpg
layout: provider
modified: '2026-10-14'
name: Zenvia
nav: Providers
network: true
overview: 'Zenvia is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Customer Cloud, WhatsApp, and Customer Experience.


  Zenvia''s developer surface includes support, engineering blog, and 11 more developer resources.'
random_paper: 13
score:
  band: minimal
  composite: 10.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.9
      facet: regulatory
      mean: 15.1
      score: 9.1
      weight: 0.15
    base: 11.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.83
  coverage:
    artifact_dirs: 13
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 46.4
    operational_transparency: 16.7
  previous_composite: 10.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/zenvia/zenvia-2026-11-03T150503.png
security:
- kind: domain-security
  name: Zenvia Domain Security
  slug: zenvia-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: zenvia
tags:
- Customer Cloud
- WhatsApp
- Customer Experience
website: https://www.zenvia.com
---
