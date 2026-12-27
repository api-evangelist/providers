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
  href: https://artifacts.apis.io/plumhq/llms/plumhq-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/plumhq-llms.txt
- group: other
  href: https://artifacts.apis.io/plumhq/hosts/plumhq-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/plumhq-hosts.yml
- group: other
  href: https://artifacts.apis.io/plumhq/vendors/plumhq-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/plumhq-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.plumhq.com/terms-and-conditions
- group: operate
  title: ''
  type: StatusPage
  url: https://status.plumhq.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.plumhq.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://www.plumhq.com/newsroom
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.plumhq.com/releases
- group: company
  title: ''
  type: Blog
  url: https://www.plumhq.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://help.plumhq.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/PlumHQ
- group: auth
  href: https://artifacts.apis.io/plumhq/security/plumhq-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/plumhq-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.plumhq.com
coverage:
  checked: '2026-12-20'
  detail: No public developer portal or API documentation was found on plumhq.com.
  evidence:
  - status: 200
    url: https://www.plumhq.com
  reason: no-developer-program
  state: none
created: '2026-12-19'
description: Plum is an employee health benefits and insurance platform based in India, offering group health, term life, and personal accident insurance for startups, SMBs, enterprises, and multinational companies. The service includes telehealth, health checkups, and mental health support, all managed through a friendly digital platform. Insurance is provided by Plum Benefits Insurance Brokers Private Limited, an IRDAI‑registered direct broker (Life & General), registration no. 897. Plum aims to simplify benefits administration, protect teams, and promote well‑being.
image: https://7937560.fs1.hubspotusercontent-na1.net/hubfs/7937560/Home%20page%20thumbnail.png
layout: provider
modified: '2026-12-19'
name: Plum
nav: Providers
network: true
overview: 'Plum is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Employee Benefits, Health Insurance, Insurance Broker, HR Platform, and India.


  Plum''s developer surface includes changelog, engineering blog, documentation, and 10 more developer resources.'
random_paper: 23
score:
  band: emerging
  composite: 14.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.89
      facet: regulatory
      mean: 16.6
      score: 10.7
      weight: 0.15
    base: 15.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.87
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 57.1
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Plum Domain Security
  slug: plumhq-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: plumhq
tags:
- Employee Benefits
- Health Insurance
- Insurance Broker
- HR Platform
- India
website: https://www.plumhq.com
---
