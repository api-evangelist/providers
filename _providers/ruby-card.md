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
  href: https://artifacts.apis.io/ruby-card/hosts/ruby-card-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/ruby-card-hosts.yml
- group: auth
  href: https://artifacts.apis.io/ruby-card/security/ruby-card-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ruby-card-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.spendruby.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ruby-card
coverage:
  checked: '2026-12-23'
  detail: Ruby Card's only owned host, www.spendruby.com, serves a Framer "Site Not Found" page with HTTP 404 on every path and api./docs.spendruby.com do not resolve, so no API, SDK, webhook or developer portal is published; its YC listing (W23, Active) describes an end-user neobank product only.
  evidence:
  - status: 404
    url: https://www.spendruby.com
  - status: 404
    url: https://www.spendruby.com/llms.txt
  - status: 0
    url: https://api.spendruby.com
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Ruby Card (Ruby) is a New York-based neobank for e-commerce businesses, founded in 2022 and part of Y Combinator's Winter 2023 batch. Its YC listing describes flexible spend management, business cards and direct integrations with commerce platforms that combine banking and commerce data into a unified view of a merchant's financial health. No public API, SDK, webhooks or developer portal was found, and its website spendruby.com returned a Framer Site Not Found page (HTTP 404) when checked on 2026-12-23.
layout: provider
modified: '2026-12-23'
name: Ruby Card
nav: Providers
network: true
overview: Ruby Card is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Banking, Neobank, E-Commerce, and Spend Management.
random_paper: 25
score:
  band: minimal
  composite: 1.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.93
      facet: regulatory
      mean: 20.4
      score: 0.9
      weight: 0.15
    base: 4.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 1.54
  coverage:
    artifact_dirs: 5
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 0.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Ruby Card Domain Security
  slug: ruby-card-domain-security
  summary_line: TLSv1.3
slug: ruby-card
tags:
- Company
- Banking
- Neobank
- E-Commerce
- Spend Management
- Fintech
website: https://www.spendruby.com
---
