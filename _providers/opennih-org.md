---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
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
- description: Public API providing access to NIH funding data, grants, and reports. No authentication required.
  name: OpenNIH API
  slug: opennih-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/opennih-org/hosts/opennih-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/opennih-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/opennih-org/vendors/opennih-org-vendors.yml
  title: ''
  type: Vendors
  url: vendors/opennih-org-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://opennih.org/trust
- group: auth
  href: https://artifacts.apis.io/opennih-org/security/opennih-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/opennih-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://opennih.org/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://opennih.org/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://opennih.org/terms
- group: operate
  title: ''
  type: Support
  url: https://opennih.org/support
coverage:
  checked: '2026-11-20'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract found on discovered hosts.
  evidence:
  - status: 530
    url: https://api.opennih.org/openapi.json
  - status: 404
    url: https://opennih.org/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-19'
description: OpenNIH provides a comprehensive public record of NIH funding, aggregating grant data from the ExPORTER corpus and the RePORTER API. It offers searchable rankings, trends, insights, and methodology details, aiming to be a free, transparent resource for researchers, policymakers, and the public. The service is anonymous, with no accounts or authentication required, and includes telemetry disclosures.
image: https://opennih.org/opengraph-image
layout: provider
modified: '2026-11-19'
name: OpenNIH
nav: Providers
network: true
overview: 'OpenNIH is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include grant data, Research Funding, Public Data, institution rankings, and funding trends.


  OpenNIH''s developer surface includes support and 7 more developer resources.'
random_paper: 6
score:
  band: emerging
  composite: 11.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 13.3
      score: 14.3
      weight: 0.15
    base: 11.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.48
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: OpenNIH Domain Security
  slug: opennih-org-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: opennih-org
tags:
- grant data
- Research Funding
- Public Data
- institution rankings
- funding trends
website: https://opennih.org/
---
