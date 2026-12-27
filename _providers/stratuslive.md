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
- description: StratusLIVE platform documentation describing CRM, fundraising, finance, and engagement modules.
  name: Ignite Platform API
  slug: ignite-platform-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/stratuslive/llms/stratuslive-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/stratuslive-llms.txt
- group: other
  href: https://artifacts.apis.io/stratuslive/hosts/stratuslive-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/stratuslive-hosts.yml
- group: other
  href: https://artifacts.apis.io/stratuslive/vendors/stratuslive-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/stratuslive-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://stratuslive.com/legal/terms-of-use/
- group: commercial
  title: ''
  type: Pricing
  url: https://stratuslive.com/pricing/
- group: company
  title: ''
  type: Newsroom
  url: https://stratuslive.com/company/press/
- group: company
  title: ''
  type: Blog
  url: https://stratuslive.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/StratusLIVE
- group: auth
  href: https://artifacts.apis.io/stratuslive/security/stratuslive-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/stratuslive-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/stratuslive/security/stratuslive-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stratuslive-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://stratuslive.com/
- group: docs
  title: ''
  type: Documentation
  url: https://stratuslive.com/platform/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://stratuslive.com/trust/
coverage:
  checked: '2026-12-22'
  detail: Documentation pages are reachable but no OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract was found.
  evidence:
  - status: 200
    url: https://stratuslive.com/platform/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-22'
description: StratusLIVE provides a nonprofit CRM and fundraising platform that leverages AI to help organizations manage donor relationships, run campaigns, and analyze fundraising data. The solution includes modules for CRM, fundraising, finance, marketing, and engagement, with AI agents that assist in prospect research, major gift identification, donor retention, and content creation. StratusLIVE aims to empower nonprofits with intelligent tools to increase efficiency, improve donor experiences, and drive higher fundraising outcomes.
image: https://stratuslive.com/og-default.png
layout: provider
modified: '2026-12-22'
name: StratusLIVE
nav: Providers
network: true
overview: 'StratusLIVE is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include CRM, Fundraising, Non-Profit, Microsoft Dynamics 365, and Artificial Intelligence.


  StratusLIVE''s developer surface includes pricing, engineering blog, documentation, and 10 more developer resources.'
random_paper: 22
score:
  band: emerging
  composite: 15.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 15.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.66
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 66.1
    operational_transparency: 4.8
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
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: StratusLIVE Domain Security
  slug: stratuslive-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: StratusLIVE Trust Center
  slug: stratuslive-trust-center
  summary_line: trust center published
slug: stratuslive
tags:
- CRM
- Fundraising
- Non-Profit
- Microsoft Dynamics 365
- Artificial Intelligence
- Engagement
website: https://stratuslive.com/
---
