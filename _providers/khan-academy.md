---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 7.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Legacy REST API previously documented at api-explorer.khanacademy.org (now redirects). Some endpoints under https://www.khanacademy.org/api/v1/ remain accessible for content topic trees and exercise d
  name: Khan Academy API v1 (Legacy / Internal)
  slug: api-v1-legacy
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/khan-academy/well-known/khan-academy-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/khan-academy-well-known.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.khanacademy.org/
- group: other
  href: https://artifacts.apis.io/khan-academy/hosts/khan-academy-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/khan-academy-hosts.yml
- group: other
  href: https://artifacts.apis.io/khan-academy/vendors/khan-academy-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/khan-academy-vendors.yml
- group: auth
  href: https://artifacts.apis.io/khan-academy/security/khan-academy-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/khan-academy-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/khan-academy/security/khan-academy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/khan-academy-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/khan
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/school/khan-academy
- group: company
  title: ''
  type: Website
  url: https://www.khanacademy.org/
- group: other
  title: ''
  type: Developer
  url: https://www.khanacademy.org/
- group: commercial
  href: https://artifacts.apis.io/khan-academy/plans/khan-academy-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/khan-academy-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/khan-academy/rate-limits/khan-academy-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/khan-academy-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/khan-academy/finops/khan-academy-finops.yml
  title: ''
  type: FinOps
  url: finops/khan-academy-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://blog.khanacademy.org/feed/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.khanacademy.org/about/docs/khan-academy-terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.khanacademy.org/about/privacy-policy
- group: docs
  title: ''
  type: APIReference
  url: https://www.khanacademy.org/api/v1/
- group: operate
  title: ''
  type: Support
  url: https://support.khanacademy.org/hc/articles/50921910588557/
created: '2026-05-08'
description: Khan Academy is a global nonprofit organization dedicated to providing a free, world‑class education for anyone, anywhere. Through its online platform, learners of all ages can access thousands of instructional videos, practice exercises, and personalized learning dashboards covering subjects from mathematics and science to humanities and test preparation. While the legacy Khan Academy API (v1) remains partially accessible for historical integrations, the organization does not maintain a publicly supported developer program or guarantee stability of these endpoints. The primary focus remains on delivering educational content directly to users via its website and mobile apps.
finops:
- has_sources: true
  method: generated
  name: Khan Academy Finops
  primary_unit: ''
  service_category: Education & Training
  slug: khan-academy-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/khan-academy.png
layout: provider
modified: '2026-05-08'
name: Khan Academy
nav: Providers
network: true
overview: 'Khan Academy is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include EdTech, E-Learning, Non-Profit, K-12, and Education.


  Khan Academy''s developer surface includes engineering blog, API reference, support, and 15 more developer resources.'
plans:
- name: Khan Academy Plans Pricing
  plan_count: 1
  slug: khan-academy-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 1
  name: Khan Academy Rate Limits
  slug: khan-academy-rate-limits
score:
  band: emerging
  composite: 17.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.38
      facet: regulatory
      mean: 18.4
      score: 20.9
      weight: 0.15
    base: 17.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.82
  coverage:
    artifact_dirs: 14
    catalog_earned: 41.0
    catalog_earned_first_party: 0.0
    catalog_gap: 74.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 11.8
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 66.1
    operational_transparency: 9.5
  previous_composite: 6.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/khan-academy/khan-academy-2026-06-20T184025.png
security:
- kind: domain-security
  name: Khan Academy Domain Security
  slug: khan-academy-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Khan Academy Trust Center
  slug: khan-academy-trust-center
  summary_line: SOC 2
slug: khan-academy
tags:
- EdTech
- E-Learning
- Non-Profit
- K-12
- Education
website: https://www.khanacademy.org/
---
