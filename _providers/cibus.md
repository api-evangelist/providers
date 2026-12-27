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
- description: Cibus provides an API for agricultural biotechnology data and services. Documentation is not publicly machine‑readable.
  name: Cibus API
  slug: cibus-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/cibus/hosts/cibus-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cibus-hosts.yml
- group: other
  href: https://artifacts.apis.io/cibus/vendors/cibus-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cibus-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cibus.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cibus.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/forgeglobal
- group: auth
  href: https://artifacts.apis.io/cibus/security/cibus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cibus-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.cibus.com/
- group: other
  href: https://artifacts.apis.io/cibus/privacy/cibus-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cibus-privacy-policy.yml
coverage:
  checked: '2026-10-08'
  detail: Documentation pages exist but no machine‑readable OpenAPI, AsyncAPI, GraphQL or other contract was found despite probing known hosts.
  evidence:
  - status: 200
    url: https://www.cibus.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-08'
description: Cibus is an agricultural biotechnology company focused on precision breeding to develop more resilient, sustainable, and vigorous crops. By leveraging nature‑identical traits and advanced gene‑editing technologies, Cibus accelerates the creation of seeds with improved yield, stress tolerance, and reduced chemical inputs, helping farmers meet the challenges of a changing climate and growing global food demand.
image: https://cdn.prod.website-files.com/6878b7b8057f5d7e488ae4bf/68b82e1f995e0b9d14bc6a9a_og_image.jpg
layout: provider
modified: '2026-10-08'
name: Cibus
nav: Providers
network: true
overview: Cibus is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Agriculture, Biotechnology, Precision Breeding, and Sustainable Food.
random_paper: 14
score:
  band: minimal
  composite: 9.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 10.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.93
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 4.8
  previous_composite: 9.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cibus/cibus-2026-11-03T124135.png
security:
- kind: domain-security
  name: Cibus Domain Security
  slug: cibus-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cibus
tags:
- Company
- Agriculture
- Biotechnology
- Precision Breeding
- Sustainable Food
website: https://www.cibus.com/
---
