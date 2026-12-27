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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 1.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: The CNCF Cloud Native Interactive Landscape is the canonical map of the cloud-native ecosystem. The landscape is generated daily from landscape.yml and enriched with data from Crunchbase and GitHub. T
  name: CNCF Cloud Native Interactive Landscape
  slug: cncf-landscape
- description: CNCF stewards an open-source project portfolio whose APIs underpin much of modern cloud infrastructure - Kubernetes API, OpenTelemetry, CloudEvents, gRPC, CNI, CSI, OCI image and runtime specs, Promet
  name: CNCF Hosted Projects (Standards Steward)
  slug: cncf-projects
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/cncf/plans/cncf-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cncf-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/cncf/rate-limits/cncf-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cncf-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cncf/finops/cncf-finops.yml
  title: ''
  type: FinOps
  url: finops/cncf-finops.yml
- group: auth
  href: https://artifacts.apis.io/cncf/security/cncf-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cncf-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.cncf.io/
- group: other
  title: CNCF Cloud Native Landscape
  type: Landscape
  url: https://landscape.cncf.io/
- group: other
  title: Graduated and Incubating Projects
  type: Catalog
  url: https://www.cncf.io/projects/
- group: company
  title: CNCF Blog
  type: Blog
  url: https://www.cncf.io/blog/
- group: build
  title: CNCF on GitHub
  type: GitHubOrganization
  url: https://github.com/cncf
- group: company
  title: All CNCF Sites
  type: About
  url: https://www.cncf.io/all-cncf/
- group: commercial
  title: Privacy Policy
  type: PrivacyPolicy
  url: https://www.linuxfoundation.org/privacy/
- group: other
  title: CNCF on X
  type: X
  url: https://twitter.com/CloudNativeFdn
- group: company
  title: CNCF on LinkedIn
  type: LinkedIn
  url: https://www.linkedin.com/company/cloud-native-computing-foundation/
- group: learn
  title: CNCF on YouTube
  type: YouTube
  url: https://www.youtube.com/c/cloudnativefdn
created: '2025-01-01'
description: The Cloud Native Computing Foundation (CNCF) is part of the Linux Foundation and hosts critical components of the global cloud-native technology infrastructure - including Kubernetes, Prometheus, Envoy, etcd, OpenTelemetry, CloudEvents, gRPC, and CNI. CNCF stewards open-source project governance and publishes the Cloud Native Interactive Landscape, a community-curated dataset (landscape.yml) of cloud-native projects and products with metadata such as GitHub stars, contributor counts, funding, and headquarters location.
finops:
- has_sources: false
  method: generated
  name: CNCF Finops
  primary_unit: request
  service_category: API
  slug: cncf-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cncf.png
layout: provider
modified: '2026-04-23'
name: CNCF
nav: Providers
network: true
overview: 'CNCF is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Cloud-Native, Containers, Kubernetes, Open Source, and Standards.


  CNCF''s developer surface includes engineering blog, YouTube channel, and 12 more developer resources.'
plans:
- name: CNCF Plans Pricing
  plan_count: 3
  slug: cncf-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 5
  name: CNCF Rate Limits
  slug: cncf-rate-limits
score:
  band: emerging
  composite: 12.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 13.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.06
  coverage:
    artifact_dirs: 9
    catalog_earned: 38.0
    catalog_earned_first_party: 0.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 64.3
    operational_transparency: 11.9
  previous_composite: 12.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cncf/cncf-2026-06-20T174634.png
security:
- kind: domain-security
  name: CNCF Domain Security
  slug: cncf-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cncf
tags:
- Cloud-Native
- Containers
- Kubernetes
- Open Source
- Standards
website: https://www.cncf.io/
---
