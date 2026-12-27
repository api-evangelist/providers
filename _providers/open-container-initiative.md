---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Open Container Initiative Agentic Access
  operation_count: 15
  slug: open-container-initiative-agentic-access
  summary_line: 15 operations · 7 acting
api_count: 1
apis:
- baseURL_template: https://{registry}
  baseurl_source: spec_template
  description: The Blobs API from Open Container Initiative — 3 operation(s) for blobs.
  name: Open Container Initiative Blobs API
  slug: open-container-initiative-blobs-api
- baseURL_template: https://{registry}
  baseurl_source: spec_template
  description: The Manifests API from Open Container Initiative — 1 operation(s) for manifests.
  name: Open Container Initiative Manifests API
  slug: open-container-initiative-manifests-api
- baseURL_template: https://{registry}
  baseurl_source: spec_template
  description: The OCI Distribution Specification API from Open Container Initiative — 1 operation(s) for oci distribution specification.
  name: Open Container Initiative OCI Distribution Specification API
  slug: open-container-initiative-oci-distribution-specification-api
- baseURL_template: https://{registry}
  baseurl_source: spec_template
  description: The Referrers API from Open Container Initiative — 1 operation(s) for referrers.
  name: Open Container Initiative Referrers API
  slug: open-container-initiative-referrers-api
- baseURL_template: https://{registry}
  baseurl_source: spec_template
  description: The Tags API from Open Container Initiative — 1 operation(s) for tags.
  name: Open Container Initiative Tags API
  slug: open-container-initiative-tags-api
artifact_total: 17
collections:
- collection_type: open
  name: OCI Distribution Specification Blobs API
  slug: open-open-container-initiative-blobs-api
- collection_type: open
  name: OCI Distribution Specification Blobs Manifests API
  slug: open-open-container-initiative-manifests-api
- collection_type: open
  name: Blobs OCI Distribution Specification API
  slug: open-open-container-initiative-oci-distribution-specification-api
- collection_type: open
  name: OCI Distribution Specification Blobs Referrers API
  slug: open-open-container-initiative-referrers-api
- collection_type: open
  name: OCI Distribution Specification Blobs Tags API
  slug: open-open-container-initiative-tags-api
- collection_type: open
  name: OCI Distribution Specification
  slug: open-open-container-initiative
common:
- group: commercial
  href: https://artifacts.apis.io/open-container-initiative/plans/open-container-initiative-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/open-container-initiative-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/open-container-initiative/rate-limits/open-container-initiative-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/open-container-initiative-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/open-container-initiative/finops/open-container-initiative-finops.yml
  title: ''
  type: FinOps
  url: finops/open-container-initiative-finops.yml
- group: agent
  href: https://artifacts.apis.io/open-container-initiative/agentic-access/open-container-initiative-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/open-container-initiative-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/open-container-initiative/security/open-container-initiative-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/open-container-initiative-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/open-container-initiative
- group: company
  title: ''
  type: Website
  url: https://opencontainers.org/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/opencontainers
- group: company
  title: ''
  type: Blog
  url: https://opencontainers.org/posts/
- group: operate
  title: ''
  type: Community
  url: https://opencontainers.org/community/overview/
- group: operate
  title: ''
  type: FAQ
  url: https://opencontainers.org/faq/
created: '2026-03-26'
description: The Open Container Initiative (OCI) is an open governance structure for creating open industry standards around container formats and runtimes, hosted under the Linux Foundation.
finops:
- has_sources: false
  method: generated
  name: Open Container Initiative Finops
  primary_unit: request
  service_category: API
  slug: open-container-initiative-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/open-container-initiative.png
layout: provider
modified: '2026-05-19'
name: Open Container Initiative
nav: Providers
network: true
overview: 'Open Container Initiative publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Blobs API, Manifests API, OCI Distribution Specification API, and 2 more. Tagged areas include Cloud-Native, Containers, OCI, Open Source, and Standards.


  The Open Container Initiative catalog on APIs.io includes 1 Spectral governance ruleset.


  Open Container Initiative''s developer surface includes engineering blog, FAQ, and 9 more developer resources.'
plans:
- name: Open Container Initiative Plans Pricing
  plan_count: 3
  slug: open-container-initiative-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 5
  name: Open Container Initiative Rate Limits
  slug: open-container-initiative-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Open Container Initiative API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: open-container-initiative-rules
score:
  band: emerging
  composite: 23.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 26.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.55
  coverage:
    artifact_dirs: 14
    catalog_earned: 37.5
    catalog_earned_first_party: 0.0
    catalog_gap: 77.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 46.0
    developer_ergonomics: 27.9
    discoverability: 48.2
    operational_transparency: 11.9
  previous_composite: 23.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 5
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/open-container-initiative/open-container-initiative-2026-06-20T190734.png
security:
- kind: domain-security
  name: Open Container Initiative Domain Security
  slug: open-container-initiative-domain-security
  summary_line: TLSv1.3 · HSTS
slug: open-container-initiative
tags:
- Cloud-Native
- Containers
- OCI
- Open Source
- Standards
website: https://opencontainers.org/
---
