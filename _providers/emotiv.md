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
  score: 7.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: design
  href: https://artifacts.apis.io/emotiv/conformance/emotiv-conformance.yml
  title: ''
  type: Conformance
  url: conformance/emotiv-conformance.yml
- group: agent
  href: https://artifacts.apis.io/emotiv/llms/emotiv-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/emotiv-llms.txt
- group: agent
  href: https://artifacts.apis.io/emotiv/well-known/emotiv-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/emotiv-well-known.yml
- group: other
  href: https://artifacts.apis.io/emotiv/hosts/emotiv-hosts.yml
  title: ''
  type: Hosts
  url: hosts/emotiv-hosts.yml
- group: other
  href: https://artifacts.apis.io/emotiv/vendors/emotiv-vendors.yml
  title: ''
  type: Vendors
  url: vendors/emotiv-vendors.yml
- group: build
  href: https://artifacts.apis.io/emotiv/packages/emotiv-packages.yml
  title: ''
  type: SDKs
  url: packages/emotiv-packages.yml
- group: build
  href: https://artifacts.apis.io/emotiv/packages/emotiv-packages.yml
  title: ''
  type: Packages
  url: packages/emotiv-packages.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://www.emotiv.com/setup?md
- group: auth
  href: https://artifacts.apis.io/emotiv/security/emotiv-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/emotiv-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.emotiv.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.emotiv.com/developer
- group: docs
  title: ''
  type: Documentation
  url: https://emotiv.gitbook.io/cortex-api
- group: company
  title: ''
  type: Blog
  url: https://www.emotiv.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Emotiv
coverage:
  checked: '2026-12-01'
  detail: Developer portal pages are rendered via Framer and contain no machine‑readable OpenAPI or other contract.
  evidence:
  - status: 200
    url: https://www.emotiv.com/developer
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-01'
description: Emotiv provides advanced brain‑computer interface hardware and software platforms for research, enterprise, and consumer applications. Their EEG headsets and cloud services enable real‑time neural data capture, processing, and analytics, supporting use‑cases from academic neuroscience to neuromarketing, mental health, and brain‑controlled interfaces. Emotiv’s solutions include the EPOC X PRO headset, Flex, Insight, and a suite of SDKs and APIs for developers to integrate brain data into applications.
image: https://framerusercontent.com/images/lvHkTvOkpTvWm6ebey1PKtHBB0w.webp
layout: provider
modified: '2026-12-01'
name: Emotiv
nav: Providers
network: true
overview: 'Emotiv is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Brain-Computer Interface, EEG, Neuroscience, and Developer Platform.


  Emotiv''s developer surface includes getting-started guide, documentation, engineering blog, and 11 more developer resources.'
random_paper: 20
score:
  band: emerging
  composite: 16.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.24
      facet: regulatory
      mean: 15.1
      score: 13.5
      weight: 0.15
    base: 16.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.01
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 55.4
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.0
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Emotiv Domain Security
  slug: emotiv-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: emotiv
tags:
- Company
- Brain-Computer Interface
- EEG
- Neuroscience
- Developer Platform
website: https://www.emotiv.com
---
