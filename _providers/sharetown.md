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
api_count: 1
apis:
- description: Partner API for ShareTown providing integration points for returns management.
  name: ShareTown Partner API
  slug: sharetown-partner-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/sharetown/llms/sharetown-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sharetown-llms.txt
- group: other
  href: https://artifacts.apis.io/sharetown/hosts/sharetown-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sharetown-hosts.yml
- group: other
  href: https://artifacts.apis.io/sharetown/vendors/sharetown-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/sharetown-vendors.yml
- group: auth
  href: https://artifacts.apis.io/sharetown/security/sharetown-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sharetown-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.sharetown.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://partner.sharetown.io
- group: docs
  title: ''
  type: Documentation
  url: https://api.sharetown.io/api-docs/partner
- group: docs
  title: ''
  type: APIReference
  url: https://api.sharetown.io/api-docs/partner
- group: company
  title: ''
  type: Blog
  url: https://www.sharetown.com/blog
- group: operate
  title: ''
  type: Support
  url: https://sharetownreps.zendesk.com/hc/en-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sharetown.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sharetown.com/terms-of-use
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 401
    url: https://api.zendesk.com/mcp
  - status: 403
    url: https://api.sharetown.io/mcp
  - status: 200
    url: https://www.sharetown.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-21'
description: Sharetown provides an oversized returns management platform for retailers and brands, enabling automated handling of large product returns. Their service connects a nationwide network of vetted representatives who coordinate pickup, inspection, and resale or disposal of returned items. The platform offers a web portal, mobile apps, and API integration to streamline the returns workflow, improve customer satisfaction, and reduce operational costs for merchants.
image: https://cdn.prod.website-files.com/66b7cc366d82f6e8392d5703/66df26f89b80aaa1e97ccd6a_Sharetown%20Hero.png
layout: provider
modified: '2026-12-21'
name: Sharetown
nav: Providers
network: true
overview: 'Sharetown is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Returns, Retail, and Platform.


  Sharetown''s developer surface includes documentation, API reference, engineering blog, support, and 8 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 14.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 15.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.64
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 55.4
    operational_transparency: 0.0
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Sharetown Domain Security
  slug: sharetown-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sharetown
tags:
- Company
- Returns
- Retail
- Platform
website: https://www.sharetown.com
---
