---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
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
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Random User Generator Agentic Access
  operation_count: 2
  slug: randomuser-agentic-access
  summary_line: 2 operations
api_count: 1
apis:
- baseURL: https://randomuser.me/api
  baseurl_source: declared
  conformant_ops: 1
  description: Generate one or more synthetic user records.
  name: Random User Generator Users API
  slug: randomuser-users-api
artifact_total: 39
collections:
- collection_type: open
  name: Random User Generator Users API
  slug: open-randomuser-users-api
- collection_type: open
  name: Random User Generator API
  slug: open-randomuser
common:
- group: operate
  title: ''
  type: Releases
  url: https://github.com/RandomAPI/Randomuser.me-Node/releases
- group: commercial
  title: MIT
  type: License
  url: https://github.com/RandomAPI/Randomuser.me-Node/blob/master/LICENSE
- group: agent
  href: https://artifacts.apis.io/randomuser/agentic-access/randomuser-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/randomuser-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/randomuser/security/randomuser-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/randomuser-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://randomuser.me
- group: docs
  title: ''
  type: Documentation
  url: https://randomuser.me/documentation
- group: operate
  title: ''
  type: ChangeLog
  url: https://randomuser.me/changelog
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/RandomAPI
- group: build
  title: Randomuser.me-Node (Canonical Source)
  type: GitHubRepository
  url: https://github.com/RandomAPI/Randomuser.me-Node
- group: other
  title: ''
  type: X
  url: https://twitter.com/randomapi
- group: commercial
  title: Free (Donation-Funded)
  type: Pricing
  url: https://randomuser.me/#donate
- group: commercial
  href: https://artifacts.apis.io/randomuser/plans/randomuser-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/randomuser-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/randomuser/rate-limits/randomuser-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/randomuser-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/randomuser/finops/randomuser-finops.yml
  title: ''
  type: FinOps
  url: finops/randomuser-finops.yml
- group: operate
  title: ''
  type: Support
  url: https://github.com/RandomAPI/Randomuser.me-Node/issues
created: '2026-06-13'
description: Free random user data API for generating realistic fake user profiles with names, addresses, photos, and contact data for UI mockups and testing. Open-source REST API with no authentication required, seedable for reproducibility, and multi-format output (JSON, CSV, YAML, XML).
examples:
- key_count: 3
  name: Random User Generator Csv Export Example
  slug: randomuser-csv-export-example
- key_count: 2
  name: Random User Generator Generate Users Example
  slug: randomuser-generate-users-example
- key_count: 3
  name: Random User Generator Paginated Seed Example
  slug: randomuser-paginated-seed-example
features:
- description: No API key, no signup, no per-key quotas; just hit the endpoint.
  name: Free and unauthenticated
- description: The same (seed, page, results, version) tuple always returns the same users.
  name: Seedable reproducibility
- description: Mix 21 nationalities (v1.4) so addresses, IDs, and phone formats stay locale-appropriate.
  name: Multi-nationality cohort
- description: Use `inc` / `exc` to keep payloads small and skip CPU-heavy fields like `login`.
  name: Field projection
- description: JSON, PrettyJSON, CSV, YAML, XML; plus JSONP via `callback`.
  name: Multi-format output
- description: Lock requests to /1.0/ through /1.4/ so upstream releases never break your fixtures.
  name: Path-pinned versioning
- description: Three resolutions (large, medium, thumbnail) hosted on randomuser.me.
  name: Pre-generated portrait images
- description: MIT-licensed Node.js codebase; self-hostable if you need air-gapped operation.
  name: Open source
finops:
- has_sources: false
  method: generated
  name: Random User Generator Finops
  primary_unit: ''
  service_category: ''
  slug: randomuser-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/randomuser.png
integrations:
- description: Documented usage with $.ajax for browser-side fetches.
  name: jQuery / AJAX
- description: Use directly from server-side JavaScript; offline module available.
  name: Node.js
- description: Pull synthetic users straight into design comps (legacy extension).
  name: Photoshop Extension
- description: Sketch plugin for filling layers with random users (legacy).
  name: Sketch Extension
- description: Multiple community MCP servers expose the API to LLM agents (pipeworx-io, hugo-85, rycid).
  name: Model Context Protocol
json_schemas:
- name: UserResponse
  property_count: 2
  slug: randomuser-user-response
- name: User
  property_count: 12
  slug: randomuser-user
json_structures:
- name: Random User Generator User Structure
  property_count: 0
  slug: randomuser-user-structure
jsonld:
- class_count: 39
  name: Randomuser Context
  property_count: 1
  slug: randomuser-context
layout: provider
modified: '2026-06-13'
name: Random User Generator
nav: Providers
network: true
overview: 'Random User Generator is listed with 1 API on the [APIs.io](https://apis.io/) network: Users API. Tagged areas include Test Data, Synthetic Data, Mock Data, Open Source, and Public APIs.


  The Random User Generator catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Random User Generator''s developer surface includes documentation, changelog, pricing, support, and 11 more developer resources.'
plans:
- name: Random User Generator Plans Pricing
  plan_count: 1
  slug: randomuser-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 0
  name: Random User Generator Rate Limits
  slug: randomuser-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Random User Generator — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: randomuser-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: Random User Generator API Rules
  rule_count: 10
  severity_counts:
    error: 6
    hint: 0
    info: 1
    warn: 3
  slug: randomuser-rules
score:
  band: emerging
  composite: 26.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    - against: base
      contribution: -0.19
      facet: open_source
      score: 25.0
      weight: 0.1
    base: 26.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.31
  coverage:
    artifact_dirs: 17
    catalog_earned: 60.5
    catalog_earned_first_party: 0.0
    catalog_gap: 54.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 13.6
    contract_quality: 31.9
    developer_ergonomics: 32.6
    discoverability: 66.1
    operational_transparency: 19.0
  open_source:
    applies: true
    score: 25.0
  previous_composite: 26.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 2
      marker_coverage: 100.0
      total: 2
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/randomuser/randomuser-2026-06-20T192554.png
security:
- kind: domain-security
  name: Random User Generator Domain Security
  slug: randomuser-domain-security
  summary_line: TLSv1.3 · DMARC
slug: randomuser
solutions:
- description: Free, public, donation-funded endpoint at randomuser.me/api.
  name: Hosted API
- description: Generate the same shape of users without network calls using the offline RandomAPI module.
  name: Offline npm module
- description: Clone Randomuser.me-Node and run the generator inside your own infrastructure.
  name: Self-hosted
tags:
- Test Data
- Synthetic Data
- Mock Data
- Open Source
- Public APIs
use_cases:
- description: Populate UI mockups, design comps, and Storybook fixtures with realistic users.
  name: Frontend prototyping
- description: Generate seeded fixtures for unit, integration, and snapshot tests.
  name: Test data for QA / CI
- description: Bulk-generate up to 5000 users per request to seed performance test runs.
  name: Load testing
- description: Request specific nationalities to validate address parsing, phone formats, and Unicode rendering.
  name: i18n / localization
- description: Populate sales demos, sandbox environments, and tutorials with realistic-looking accounts.
  name: Demo content
- description: Use the picture URLs as throwaway avatars for prototyping.
  name: Avatar placeholders
website: https://randomuser.me
---
