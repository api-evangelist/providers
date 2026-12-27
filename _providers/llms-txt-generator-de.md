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
    agent_card: conformant
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 10.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/llms-txt-generator-de/llms/llms-txt-generator-de-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/llms-txt-generator-de-llms.txt
- group: other
  href: https://artifacts.apis.io/llms-txt-generator-de/a2a/llms-txt-generator-de-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/llms-txt-generator-de-a2a.yml
- group: agent
  href: https://artifacts.apis.io/llms-txt-generator-de/well-known/llms-txt-generator-de-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/llms-txt-generator-de-well-known.yml
- group: other
  href: https://artifacts.apis.io/llms-txt-generator-de/hosts/llms-txt-generator-de-hosts.yml
  title: ''
  type: Hosts
  url: hosts/llms-txt-generator-de-hosts.yml
- group: other
  href: https://artifacts.apis.io/llms-txt-generator-de/vendors/llms-txt-generator-de-vendors.yml
  title: ''
  type: Vendors
  url: vendors/llms-txt-generator-de-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://www.llms-txt-generator.de/support
- group: company
  title: ''
  type: Blog
  url: https://www.llms-txt-generator.de/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/llms-txt-generator
- group: auth
  href: https://artifacts.apis.io/llms-txt-generator-de/security/llms-txt-generator-de-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/llms-txt-generator-de-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://llms-txt-generator.de/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.llms-txt-generator.de/datenschutz
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.llms-txt-generator.de/agb
- group: other
  title: ''
  type: Imprint
  url: https://www.llms-txt-generator.de/impressum
coverage:
  checked: '2026-11-17'
  detail: API reference page redirects without providing an OpenAPI or other machine‑readable contract.
  evidence:
  - status: 308
    url: https://www.llms-txt-generator.de/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-17'
description: llms.txt Generator provides a free online tool to create llms.txt files, which are machine‑readable specifications for AI crawlers. The service scans public webpages, extracts content, and generates a markdown‑based llms.txt that can be placed in a site’s root. It offers validation, comparison with robots.txt, and monitoring of llms.txt health, all without requiring registration. The platform targets SEO professionals, developers, and content creators seeking transparent AI data access.
image: https://www.llms-txt-generator.de/og-image.png
layout: provider
modified: '2026-11-17'
name: llms.txt Generator
nav: Providers
network: true
overview: 'llms.txt Generator is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, SEO, Content, Generator, and Open Source.


  llms.txt Generator''s developer surface includes support, engineering blog, and 11 more developer resources.'
random_paper: 15
score:
  band: minimal
  composite: 11.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 12.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.12
  coverage:
    artifact_dirs: 12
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
    operational_transparency: 4.8
  previous_composite: 11.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/llms-txt-generator-de/llms-txt-generator-de-2026-12-08T225040.png
security:
- kind: domain-security
  name: llms.txt Generator Domain Security
  slug: llms-txt-generator-de-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: llms-txt-generator-de
tags:
- Artificial Intelligence
- SEO
- Content
- Generator
- Open Source
website: https://llms-txt-generator.de/
---
