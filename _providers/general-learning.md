---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 53.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: General Learning Agentic Access
  operation_count: 2
  slug: general-learning-agentic-access
  summary_line: 2 operations
api_count: 2
apis:
- baseURL: https://mathsgenie.co.uk
  baseurl_source: declared
  description: Canonical public revision-resource discovery.
  name: General Learning Resources API
  slug: general-learning-resources-api
artifact_total: 11
common:
- group: agent
  href: https://artifacts.apis.io/general-learning/agentic-access/general-learning-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/general-learning-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/general-learning/plans/general-learning-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/general-learning-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/general-learning/rules/general-learning-rules.yml
  title: ''
  type: Spectral
  url: rules/general-learning-rules.yml
- group: design
  href: https://artifacts.apis.io/general-learning/json-ld/general-learning-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/general-learning-context.jsonld
- group: design
  href: https://artifacts.apis.io/general-learning/vocabulary/general-learning-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/general-learning-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/general-learning/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/general-learning/data-model/general-learning-data-model.yml
  title: ''
  type: DataModel
  url: data-model/general-learning-data-model.yml
- group: design
  href: https://artifacts.apis.io/general-learning/conventions/general-learning-conventions.yml
  title: ''
  type: Conventions
  url: conventions/general-learning-conventions.yml
- group: auth
  href: https://artifacts.apis.io/general-learning/authentication/general-learning-authentication.yml
  title: ''
  type: Authentication
  url: authentication/general-learning-authentication.yml
- group: operate
  href: https://artifacts.apis.io/general-learning/lifecycle/general-learning-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/general-learning-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/general-learning/lifecycle/general-learning-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/general-learning-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/general-learning/errors/general-learning-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/general-learning-problem-types.yml
- group: design
  href: https://artifacts.apis.io/general-learning/conformance/general-learning-conformance.yml
  title: ''
  type: Conformance
  url: conformance/general-learning-conformance.yml
- group: other
  href: https://artifacts.apis.io/general-learning/overlays/general-learning-mathsgenie-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/general-learning-mathsgenie-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/general-learning/well-known/general-learning-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/general-learning-www-security.txt
- group: agent
  href: https://artifacts.apis.io/general-learning/well-known/general-learning-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/general-learning-well-known.yml
- group: other
  href: https://artifacts.apis.io/general-learning/hosts/general-learning-hosts.yml
  title: ''
  type: Hosts
  url: hosts/general-learning-hosts.yml
- group: other
  href: https://artifacts.apis.io/general-learning/vendors/general-learning-vendors.yml
  title: ''
  type: Vendors
  url: vendors/general-learning-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://www.generallearning.com/
- group: auth
  href: https://artifacts.apis.io/general-learning/security/general-learning-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/general-learning-domain-security.yml
- group: operate
  title: ''
  type: Community
  url: https://www.generallearning.com/community
- group: company
  title: ''
  type: Careers
  url: https://www.generallearning.com/careers
- group: other
  title: ''
  type: BrandAssets
  url: https://www.generallearning.com/brand
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/study-dojo/
- group: other
  title: ''
  type: Email
  url: mailto:info@generallearning.com
created: '2026-12-16'
description: 'General Learning is a Y Combinator-backed education technology company whose stated mission is "Accelerating Humanity''s Rate of Learning." It builds AI tutoring and study platforms that read student state and route what to teach next: RevisionDojo for the International Baccalaureate (IB MYP and IB Diploma), OnePrep for US SAT, ACT and AP exams, and MathsGenie for UK GCSE and A-level curricula. Its public site (generallearning.com) presents the company, its products, community and careers. The developer surface lives on the product domains: RevisionDojo and MathsGenie each publish a read-only public resource-discovery API with an OpenAPI 3.1 contract.'
image: https://www.generallearning.com/images/general-learning-og-image.jpg
json_schemas:
- name: ResourceListResponse
  property_count: 2
  slug: general-learning-resource-list-response
jsonld:
- class_count: 3
  name: General Learning Context
  property_count: 8
  slug: general-learning-context
layout: provider
modified: '2026-12-16'
name: General Learning
nav: Providers
network: true
overview: 'General Learning publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 1 API: Resources API. Tagged areas include Company, Education, EdTech, Artificial Intelligence, and AI Tutoring.


  The General Learning catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  General Learning''s developer surface includes authentication and 24 more developer resources.'
plans:
- name: General Learning Plans Pricing
  plan_count: 3
  slug: general-learning-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 0
  name: General Learning Rate Limits
  slug: general-learning-rate-limits
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: General Learning API Rules
  rule_count: 47
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 1
  slug: general-learning-rules
score:
  band: developing
  composite: 39.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.02
      facet: regulatory
      mean: 18.4
      score: 18.5
      weight: 0.15
    base: 39.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.45
  coverage:
    artifact_dirs: 25
    catalog_earned: 65.2
    catalog_earned_first_party: 12.0
    catalog_gap: 49.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -2.1
  facets:
    access_clarity: 25.5
    contract_governance: 35.6
    contract_quality: 58.4
    developer_ergonomics: 27.3
    discoverability: 78.3
    operational_transparency: 16.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 18.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: General Learning Authentication
  slug: general-learning-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: General Learning Domain Security
  slug: general-learning-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 2
skills:
- name: discover-mathsgenie-resources
  slug: general-learning-discover-mathsgenie-resources
  url: https://artifacts.apis.io/general-learning/skills/general-learning-discover-mathsgenie-resources.md
- name: discover-revisiondojo-resources
  slug: general-learning-discover-revisiondojo-resources
  url: https://artifacts.apis.io/general-learning/skills/general-learning-discover-revisiondojo-resources.md
slug: general-learning
tags:
- Company
- Education
- EdTech
- Artificial Intelligence
- AI Tutoring
- Test Preparation
- Y Combinator
website: https://www.generallearning.com/
---
