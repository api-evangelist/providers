---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 25.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: RescueGroups.org Agentic Access
  operation_count: 12
  slug: rescuegroups-org-agentic-access
  summary_line: 12 operations · 2 acting
api_count: 1
apis:
- baseURL: https://api.rescuegroups.org/v5
  baseurl_source: declared
  description: Search and retrieve adoptable animal records.
  name: RescueGroups.org Animals API
  slug: rescuegroups-org-animals-api
- baseURL: https://api.rescuegroups.org/v5
  baseurl_source: declared
  description: Obtain bearer tokens for authenticated access.
  name: RescueGroups.org Authentication API
  slug: rescuegroups-org-authentication-api
- baseURL: https://api.rescuegroups.org/v5
  baseurl_source: declared
  description: Retrieve animal breed reference data.
  name: RescueGroups.org Breeds API
  slug: rescuegroups-org-breeds-api
- baseURL: https://api.rescuegroups.org/v5
  baseurl_source: declared
  description: Retrieve animal color reference data.
  name: RescueGroups.org Colors API
  slug: rescuegroups-org-colors-api
- baseURL: https://api.rescuegroups.org/v5
  baseurl_source: declared
  description: Search and retrieve rescue organization records.
  name: RescueGroups.org Organizations API
  slug: rescuegroups-org-organizations-api
- baseURL: https://api.rescuegroups.org/v5
  baseurl_source: declared
  description: Retrieve animal pattern reference data.
  name: RescueGroups.org Patterns API
  slug: rescuegroups-org-patterns-api
- baseURL: https://api.rescuegroups.org/v5
  baseurl_source: declared
  description: Manage organization pet lists.
  name: RescueGroups.org Pet Lists API
  slug: rescuegroups-org-pet-lists-api
- baseURL: https://api.rescuegroups.org/v5
  baseurl_source: declared
  description: Retrieve animal species reference data.
  name: RescueGroups.org Species API
  slug: rescuegroups-org-species-api
artifact_total: 30
collections:
- collection_type: open
  name: RescueGroups.org Animals API
  slug: open-rescuegroups-org-animals-api
- collection_type: open
  name: RescueGroups.org Animals Authentication API
  slug: open-rescuegroups-org-authentication-api
- collection_type: open
  name: RescueGroups.org Animals Breeds API
  slug: open-rescuegroups-org-breeds-api
- collection_type: open
  name: RescueGroups.org Animals Colors API
  slug: open-rescuegroups-org-colors-api
- collection_type: open
  name: RescueGroups.org Animals Organizations API
  slug: open-rescuegroups-org-organizations-api
- collection_type: open
  name: RescueGroups.org Animals Patterns API
  slug: open-rescuegroups-org-patterns-api
- collection_type: open
  name: RescueGroups.org Animals Pet Lists API
  slug: open-rescuegroups-org-pet-lists-api
- collection_type: open
  name: RescueGroups.org Animals Species API
  slug: open-rescuegroups-org-species-api
- collection_type: open
  name: RescueGroups.org API
  slug: open-rescuegroups-org
common:
- group: commercial
  href: https://artifacts.apis.io/rescuegroups-org/plans/rescuegroups-org-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rescuegroups-org-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/rescuegroups-org/rate-limits/rescuegroups-org-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rescuegroups-org-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/rescuegroups-org/finops/rescuegroups-org-finops.yml
  title: ''
  type: FinOps
  url: finops/rescuegroups-org-finops.yml
- group: agent
  href: https://artifacts.apis.io/rescuegroups-org/agentic-access/rescuegroups-org-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/rescuegroups-org-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/rescuegroups-org/security/rescuegroups-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rescuegroups-org-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/rescuegroups-org/authentication/rescuegroups-org-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rescuegroups-org-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/rescuegroups-org
- group: company
  title: ''
  type: Website
  url: https://rescuegroups.org/
- group: docs
  title: ''
  type: Documentation
  url: https://userguide.rescuegroups.org/spaces/APIDG/pages/8192120/API+Developers+Guide+Home
- group: build
  title: ''
  type: PostmanCollection
  url: https://documenter.getpostman.com/view/60615/SWT5j1e4
- group: operate
  title: ''
  type: CommunityForum
  url: https://groups.google.com/a/rescuegroups.org/g/apidev
- group: auth
  title: ''
  type: Authentication
  url: https://userguide.rescuegroups.org/spaces/APIDG/pages/24053254/v5
- group: company
  title: ''
  type: About
  url: https://rescuegroups.org/about/
- group: company
  title: ''
  type: Blog
  url: https://rescuegroups.org/feed/
created: '2025-01-07'
description: RescueGroups.org provides the only updatable HTTP/JSON API for adoptable pet data, offering comprehensive search across animals, organizations, breeds, species, colors, and patterns with geodistance filtering. The API supports both public read-only access via API key and authenticated write access via bearer token, enabling rescue organizations to manage and share pet adoption data in real time.
examples:
- key_count: 4
  name: RescueGroups.org Search Animals Example
  slug: rescuegroups-org-search-animals-example
finops:
- has_sources: false
  method: generated
  name: RescueGroups.org Finops
  primary_unit: request
  service_category: API
  slug: rescuegroups-org-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/rescuegroups-org.png
json_schemas:
- name: RescueGroups.org Animal
  property_count: 4
  slug: rescuegroups-org-animal
- name: RescueGroups.org Organization
  property_count: 3
  slug: rescuegroups-org-organization
json_structures:
- name: RescueGroups.org Animal Structure
  property_count: 0
  slug: rescuegroups-org-animal-structure
jsonld:
- class_count: 15
  name: Rescuegroups Org Context
  property_count: 0
  slug: rescuegroups-org-context
layout: provider
modified: '2026-05-19'
name: RescueGroups.org
nav: Providers
network: true
overview: 'RescueGroups.org publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Animals API, Authentication API, Breeds API, and 5 more. Tagged areas include Animals, Pet Adoption, Rescue, and Animal Welfare.


  The RescueGroups.org catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  RescueGroups.org''s developer surface includes authentication, documentation, engineering blog, and 11 more developer resources.'
plans:
- name: RescueGroups.org Plans Pricing
  plan_count: 3
  slug: rescuegroups-org-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 5
  name: RescueGroups.org Rate Limits
  slug: rescuegroups-org-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: RescueGroups.org — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: rescuegroups-org-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 11
  extends: []
  name: RescueGroups.org API Rules
  rule_count: 11
  severity_counts:
    error: 2
    hint: 0
    info: 2
    warn: 7
  slug: rescuegroups-org-rules
score:
  band: thin
  composite: 33.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.24
      facet: regulatory
      mean: 15.1
      score: 13.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.14
  coverage:
    artifact_dirs: 19
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 23.5
    contract_quality: 71.1
    developer_ergonomics: 27.9
    discoverability: 57.1
    operational_transparency: 7.1
  previous_composite: 33.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/rescuegroups-org/rescuegroups-org-2026-06-20T192931.png
security:
- kind: authentication
  name: RescueGroups.org Authentication
  slug: rescuegroups-org-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: RescueGroups.org Domain Security
  slug: rescuegroups-org-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: rescuegroups-org
tags:
- Animals
- Pet Adoption
- Rescue
- Animal Welfare
website: https://rescuegroups.org/
---
