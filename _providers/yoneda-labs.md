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
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/creativetimofficial
- group: other
  href: https://artifacts.apis.io/yoneda-labs/hosts/yoneda-labs-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/yoneda-labs-hosts.yml
- group: auth
  href: https://artifacts.apis.io/yoneda-labs/security/yoneda-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/yoneda-labs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.yonedalabs.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.yonedalabs.com/static/html/index.html
- group: company
  title: ''
  type: Blog
  url: https://www.yonedalabs.com/blog/
- group: other
  title: ''
  type: Leadership
  url: https://www.yonedalabs.com/about-us/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.yonedalabs.com/privacy-policy/
- group: operate
  title: ''
  type: Support
  url: https://www.yonedalabs.com/contact-us/
- group: company
  title: ''
  type: Careers
  url: https://www.yonedalabs.com/careers/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.yonedalabs.com/privacy-policy/
coverage:
  checked: '2026-12-24'
  detail: Yoneda Labs sells HTE lab services and licensed desktop software (Yoneda Optimize, whose Sphinx user guide at /docs covers only installer download and app usage); no API reference, spec, SDK or developer program is published, and api.yonedalabs.com does not resolve.
  evidence:
  - status: 200
    url: https://www.yonedalabs.com/static/html/index.html
  - status: 200
    url: https://www.yonedalabs.com/products/
  - status: 200
    url: https://www.yonedalabs.com/
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: Yoneda Labs Inc. is a San Francisco chemistry company, backed by Y Combinator, that runs a high-throughput experimentation (HTE) wet lab combined with automation and AI reactivity models to troubleshoot, optimize and scout chemical reactions and synthesize compound libraries for medicinal and process chemistry teams. Its software products are Yoneda Predict (reaction condition prediction), Yoneda Optimize (a licensed desktop application for reaction optimization, documented at yonedalabs.com/docs) and Yoneda Analyze (automated LC-MS spectra analysis). The company publishes no public API, SDK or developer program; products are sold via demo and license.
layout: provider
modified: '2026-12-24'
name: Yoneda Labs
nav: Providers
network: true
overview: 'Yoneda Labs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Chemistry, Artificial Intelligence, Machine Learning, and Drug Discovery.


  Yoneda Labs'' developer surface includes documentation, engineering blog, support, and 8 more developer resources.'
random_paper: 23
score:
  band: minimal
  composite: 9.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.72
      facet: regulatory
      mean: 12.1
      score: 7.3
      weight: 0.15
    base: 10.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.5
  coverage:
    artifact_dirs: 6
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 46.4
    operational_transparency: 4.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Yoneda Labs Domain Security
  slug: yoneda-labs-domain-security
  summary_line: TLSv1.3 · DMARC
slug: yoneda-labs
tags:
- Company
- Chemistry
- Artificial Intelligence
- Machine Learning
- Drug Discovery
- Laboratory Automation
- Life Sciences
website: https://www.yonedalabs.com
---
