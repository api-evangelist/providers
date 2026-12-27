---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Ninetailed Agentic Access
  operation_count: 6
  slug: ninetailed-agentic-access
  summary_line: 6 operations · 5 acting
api_count: 1
apis:
- baseURL: https://experience.ninetailed.co/v2
  baseurl_source: declared
  description: Batch event ingestion endpoints for profile enrichment.
  name: Ninetailed Events API
  slug: ninetailed-events-api
- baseURL: https://experience.ninetailed.co/v2
  baseurl_source: declared
  description: Operations for creating, reading, updating, and deleting visitor profiles.
  name: Ninetailed Profiles API
  slug: ninetailed-profiles-api
artifact_total: 19
collections:
- collection_type: open
  name: Ninetailed Experience Events API
  slug: open-ninetailed-events-api
- collection_type: open
  name: Ninetailed Experience Events Profiles API
  slug: open-ninetailed-profiles-api
common:
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/ninetailed/overview
- group: other
  href: https://artifacts.apis.io/ninetailed/capabilities/ninetailed-capability-edges.yml
  title: Ninetailed Business Capability Map
  type: CapabilityMap
  url: capabilities/ninetailed-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/ninetailed/agentic-access/ninetailed-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ninetailed-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/ninetailed/security/ninetailed-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/ninetailed-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/ninetailed/security/ninetailed-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ninetailed-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ninetailed/security/ninetailed-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ninetailed-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.contentful.com/products/personalization/
- group: docs
  title: ''
  type: Documentation
  url: https://www.contentful.com/developers/docs/ninetailed/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/ninetailed-inc
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ninetailed
- group: company
  title: ''
  type: Blog
  url: https://medium.com/@Ninetailed
- group: commercial
  title: ''
  type: Pricing
  url: https://www.contentful.com/pricing/
- group: operate
  title: ''
  type: StatusPage
  url: https://ninetailedstatus.com/
- group: other
  title: ''
  type: X
  url: https://x.com/ninetailedhq
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.contentful.com/developers/docs/ninetailed/ninetailed-changelog/
- group: commercial
  href: https://artifacts.apis.io/ninetailed/plans/ninetailed-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ninetailed-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ninetailed/rate-limits/ninetailed-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ninetailed-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ninetailed/finops/ninetailed-finops.yml
  title: ''
  type: FinOps
  url: finops/ninetailed-finops.yml
created: '2026-06-13'
description: Ninetailed (now Contentful Personalization) is an API-first personalization and experimentation platform for content-rich applications. It provides a REST-based Experience API for managing visitor profiles, defining audience segments, running A/B tests, and delivering personalized experiences at the edge. SDKs are available for JavaScript, React, Next.js, Node.js, and React Native.
examples:
- key_count: 4
  name: Batch Events Sync
  slug: batch-events-sync
- key_count: 4
  name: Create Profile
  slug: create-profile
- key_count: 4
  name: Update Profile Identify
  slug: update-profile-identify
finops:
- has_sources: false
  method: generated
  name: Ninetailed Finops
  primary_unit: ''
  service_category: ''
  slug: ninetailed-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ninetailed.png
json_schemas:
- name: NinetailedEvent
  property_count: 7
  slug: ninetailed-event
- name: NinetailedExperience
  property_count: 4
  slug: ninetailed-experience
- name: NinetailedProfile
  property_count: 9
  slug: ninetailed-profile
jsonld:
- class_count: 10
  name: Ninetailed Context
  property_count: 39
  slug: ninetailed-context
layout: provider
modified: '2026-06-13'
name: Ninetailed
nav: Providers
network: true
overview: 'Ninetailed publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Events API and Profiles API. Tagged areas include Personalization, Experimentation, A/B Testing, Audience Segmentation, and Feature Flags.


  The Ninetailed catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Ninetailed''s developer surface includes documentation, engineering blog, pricing, changelog, and 14 more developer resources.'
plans:
- name: Ninetailed Plans Pricing
  plan_count: 3
  slug: ninetailed-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 4
  name: Ninetailed Rate Limits
  slug: ninetailed-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Ninetailed — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: ninetailed-jsonschema-spectral-rules
score:
  band: thin
  composite: 35.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.13
      facet: regulatory
      mean: 15.1
      score: 22.6
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 33.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.87
  coverage:
    artifact_dirs: 18
    catalog_earned: 57.3
    catalog_earned_first_party: 0.0
    catalog_gap: 57.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 9.8
    contract_quality: 66.5
    developer_ergonomics: 8.1
    discoverability: 66.1
    operational_transparency: 35.7
  previous_composite: 35.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/ninetailed/ninetailed-2026-06-20T190329.png
security:
- kind: domain-security
  name: Ninetailed Domain Security
  slug: ninetailed-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Ninetailed Vulnerability Disclosure
  slug: ninetailed-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Ninetailed Trust Center
  slug: ninetailed-trust-center
  summary_line: SOC 2, ISO 27001
slug: ninetailed
tags:
- Personalization
- Experimentation
- A/B Testing
- Audience Segmentation
- Feature Flags
- Edge Computing
- Content Management
website: https://www.contentful.com/products/personalization/
---
