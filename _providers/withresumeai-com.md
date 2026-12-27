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
- group: other
  href: https://artifacts.apis.io/withresumeai-com/hosts/withresumeai-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/withresumeai-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/withresumeai-com/vendors/withresumeai-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/withresumeai-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/withresumeai-com/packages/withresumeai-com-packages.yml
  title: ''
  type: SDKs
  url: packages/withresumeai-com-packages.yml
- group: build
  href: https://artifacts.apis.io/withresumeai-com/packages/withresumeai-com-packages.yml
  title: ''
  type: Packages
  url: packages/withresumeai-com-packages.yml
- group: auth
  href: https://artifacts.apis.io/withresumeai-com/security/withresumeai-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/withresumeai-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://withresumeai.com/
- group: docs
  title: ''
  type: APIReference
  url: https://withresumeai.com/developers
- group: commercial
  title: ''
  type: Pricing
  url: https://withresumeai.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://withresumeai.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://withresumeai.com/builder/new
coverage:
  checked: '2026-11-29'
  detail: Provider documentation is HTML pages without any published OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL specifications.
  evidence:
  - status: 200
    url: https://withresumeai.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-28'
description: ResumeAI is an AI‑powered resume builder and Applicant Tracking System (ATS) optimization platform. It helps job seekers demystify ATS screening by allowing them to paste their resume, receive a detailed ATS reading, and get actionable edits. The service offers free tools such as a resume grader, bullet‑point generator, and keyword extractor, while also providing paid premium features for deeper analysis and customization.
image: https://withresumeai.com/og?title=ResumeAI&subtitle=AI%20Resume%20Builder%20%26%20Free%20ATS%20Score%20Checker&type=page
layout: provider
modified: '2026-11-28'
name: ResumeAI
nav: Providers
network: true
overview: 'ResumeAI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Resume Builder, ATS Checker, AI Writing, Job Search Tools, and Career Services.


  ResumeAI''s developer surface includes API reference, pricing, engineering blog, getting-started guide, and 6 more developer resources.'
random_paper: 27
score:
  band: minimal
  composite: 7.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 9.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.39
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 17.4
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ResumeAI Domain Security
  slug: withresumeai-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: withresumeai-com
tags:
- Resume Builder
- ATS Checker
- AI Writing
- Job Search Tools
- Career Services
website: https://withresumeai.com/
---
