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
artifact_total: 2
common:
- group: auth
  title: ''
  type: Security
  url: https://en.silicann.com/vulnerability-disclosure-policy
- group: auth
  href: https://artifacts.apis.io/silicann-com/well-known/silicann-com-silicann-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/silicann-com-silicann-security.txt
- group: auth
  href: https://artifacts.apis.io/silicann-com/well-known/silicann-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/silicann-com-security.txt
- group: auth
  href: https://artifacts.apis.io/silicann-com/well-known/silicann-com-en-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/silicann-com-en-security.txt
- group: agent
  href: https://artifacts.apis.io/silicann-com/well-known/silicann-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/silicann-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/silicann-com/hosts/silicann-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/silicann-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/silicann-com/packages/silicann-com-packages.yml
  title: ''
  type: SDKs
  url: packages/silicann-com-packages.yml
- group: build
  href: https://artifacts.apis.io/silicann-com/packages/silicann-com-packages.yml
  title: ''
  type: Packages
  url: packages/silicann-com-packages.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/silicann
- group: auth
  href: https://artifacts.apis.io/silicann-com/security/silicann-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/silicann-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/silicann-com/security/silicann-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/silicann-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.silicann.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.silicann.com/impressum
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.silicann.com/datenschutz
- group: company
  title: ''
  type: Blog
  url: https://www.silicann.com/blog
created: '2026-11-24'
description: Silicann Systems GmbH develops near‑infrared spectrometer solutions for industrial process analytics, offering sensor hardware, software integration, and consulting services. Their products target food, pharmaceutical, cosmetics, and other manufacturing sectors, enabling rapid, non‑destructive material analysis. The company emphasizes long‑term reliability, custom development, and support for research and production environments.
layout: provider
modified: '2026-11-24'
name: Silicann Systems GmbH
nav: Providers
network: true
overview: 'Silicann Systems GmbH is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Spectroscopy, Sensors, Industrial Automation, Process Analytics, and Near-Infrared.


  Silicann Systems GmbH''s developer surface includes documentation, engineering blog, and 13 more developer resources.'
random_paper: 13
score:
  band: emerging
  composite: 13.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.29
      facet: regulatory
      mean: 15.1
      score: 17.0
      weight: 0.15
    base: 12.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.1
  coverage:
    artifact_dirs: 9
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 55.4
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Silicann Systems GmbH Domain Security
  slug: silicann-com-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Silicann Systems GmbH Vulnerability Disclosure
  slug: silicann-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: silicann-com
tags:
- Spectroscopy
- Sensors
- Industrial Automation
- Process Analytics
- Near-Infrared
website: https://www.silicann.com/
---
