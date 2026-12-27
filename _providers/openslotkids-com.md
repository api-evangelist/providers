---
access_model:
  confidence: low
  label: Paid · Requires approval
  onboarding: approval
  pricing: paid
  public: false
  source:
  - plans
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
- description: Read‑only JSON API providing licensed childcare center data.
  name: OpenSlotKids API
  slug: openslotkids-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/openslotkids-com/plans/openslotkids-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/openslotkids-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/openslotkids-com/llms/openslotkids-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/openslotkids-com-llms.txt
- group: other
  href: https://artifacts.apis.io/openslotkids-com/hosts/openslotkids-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/openslotkids-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/openslotkids-com/vendors/openslotkids-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/openslotkids-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://openslotkids.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://openslotkids.com/privacy/
- group: auth
  href: https://artifacts.apis.io/openslotkids-com/security/openslotkids-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openslotkids-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://openslotkids.com
- group: docs
  title: ''
  type: Documentation
  url: https://openslotkids.com/api/v1/meta.json
coverage:
  checked: '2026-12-08'
  detail: Provider offers a read‑only JSON API but no OpenAPI/AsyncAPI/GraphQL contract is published.
  evidence:
  - status: 200
    url: https://openslotkids.com/api/v1/meta.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-08'
description: OpenSlotKids provides a public, read‑only JSON API that lists licensed childcare centers with confirmed openings across Texas. The service aggregates data from Texas HHSC Child Care Regulation public records and offers endpoints such as /api/v1/pilot-centers.json and /api/v1/meta.json. It is free for parents to search for available child‑care slots by age group and location, with up‑to‑date confirmation dates directly from the centers.
image: https://openslotkids.com/assets/img/hero-circle-1200.jpg
layout: provider
modified: '2026-12-08'
name: OpenSlotKids
nav: Providers
network: true
overview: 'OpenSlotKids is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Childcare, Texas, and Open Data.


  OpenSlotKids'' developer surface includes documentation and 8 more developer resources.'
plans:
- name: OpenSlotKids Plans Pricing
  plan_count: 1
  slug: openslotkids-com-plans-pricing
random_paper: 35
score:
  band: emerging
  composite: 13.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.56
      facet: regulatory
      mean: 13.3
      score: 9.6
      weight: 0.15
    base: 14.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.65
  coverage:
    artifact_dirs: 9
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 13.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: OpenSlotKids Domain Security
  slug: openslotkids-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: openslotkids-com
tags:
- Company
- Childcare
- Texas
- Open Data
website: https://openslotkids.com
---
