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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: ReadyWorks provides an agentic IT operations platform with AI-driven automation for IT infrastructure.
  name: ReadyWorks API
  slug: readyworks-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/readyworks/well-known/readyworks-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/readyworks-well-known.yml
- group: other
  href: https://artifacts.apis.io/readyworks/hosts/readyworks-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/readyworks-hosts.yml
- group: other
  href: https://artifacts.apis.io/readyworks/vendors/readyworks-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/readyworks-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.readyworks.ai/terms
- group: operate
  title: ''
  type: StatusPage
  url: http://status.readyworks.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.readyworks.ai/privacy-policy
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.readyworks.com/
- group: company
  title: ''
  type: Blog
  url: https://www.readyworks.ai/blog
- group: docs
  title: ''
  type: Documentation
  url: https://help.readyworks.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ReadyWorks
- group: auth
  href: https://artifacts.apis.io/readyworks/security/readyworks-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/readyworks-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://readyworks.com
created: '2026-12-20'
description: ReadyWorks provides an agentic IT operations platform that leverages AI to analyze, recommend, and execute infrastructure tasks across multi‑vendor environments. The solution covers endpoints, servers, storage, virtualization, and cloud resources, offering lifecycle management, migration, and automation while maintaining audit trails and guardrails. ReadyWorks aims to accelerate IT initiatives, reduce manual effort, and improve reliability for enterprise IT estates.
image: https://www.readyworks.ai/hubfs/ReadyWorks-LetterMark-Favicon_1000x800.jpg
layout: provider
modified: '2026-12-20'
name: ReadyWorks
nav: Providers
network: true
overview: 'ReadyWorks is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, IT Operations, AI Platform, Enterprise, and Automation.


  ReadyWorks'' developer surface includes engineering blog, documentation, and 10 more developer resources.'
random_paper: 19
score:
  band: emerging
  composite: 15.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 15.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.94
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 57.1
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ReadyWorks Domain Security
  slug: readyworks-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: readyworks
tags:
- Company
- IT Operations
- AI Platform
- Enterprise
- Automation
website: https://readyworks.com
---
