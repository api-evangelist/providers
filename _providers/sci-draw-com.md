---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: verified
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: SciDraw AI Agentic Access
  operation_count: 6
  slug: sci-draw-com-agentic-access
  summary_line: 6 operations · 4 acting
api_count: 1
apis:
- baseURL: https://sci-draw.com
  baseurl_source: declared
  description: Create chart jobs from tabular data.
  name: SciDraw AI Charts API
  slug: sci-draw-com-charts-api
- baseURL: https://sci-draw.com
  baseurl_source: declared
  description: Read the available balance.
  name: SciDraw AI Credits API
  slug: sci-draw-com-credits-api
- baseURL: https://sci-draw.com
  baseurl_source: declared
  description: Create image jobs.
  name: SciDraw AI Images API
  slug: sci-draw-com-images-api
- baseURL: https://sci-draw.com
  baseurl_source: declared
  description: Read job state and output files.
  name: SciDraw AI Jobs API
  slug: sci-draw-com-jobs-api
artifact_total: 10
common:
- group: other
  href: https://artifacts.apis.io/sci-draw-com/capabilities/sci-draw-com-capability-edges.yml
  title: SciDraw AI Business Capability Map
  type: CapabilityMap
  url: capabilities/sci-draw-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/sci-draw-com/agentic-access/sci-draw-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sci-draw-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/sci-draw-com/plans/sci-draw-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sci-draw-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/sci-draw-com/rules/sci-draw-com-rules.yml
  title: ''
  type: Spectral
  url: rules/sci-draw-com-rules.yml
- group: design
  href: https://artifacts.apis.io/sci-draw-com/json-ld/sci-draw-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sci-draw-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/sci-draw-com/vocabulary/sci-draw-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sci-draw-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/sci-draw-com/data-model/sci-draw-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sci-draw-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/sci-draw-com/conventions/sci-draw-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/sci-draw-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/sci-draw-com/conventions/sci-draw-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sci-draw-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/sci-draw-com/authentication/sci-draw-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sci-draw-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/sci-draw-com/errors/sci-draw-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sci-draw-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sci-draw-com/conformance/sci-draw-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sci-draw-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sci-draw-com/llms/sci-draw-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sci-draw-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/sci-draw-com/well-known/sci-draw-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sci-draw-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/sci-draw-com/hosts/sci-draw-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sci-draw-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/sci-draw-com/vendors/sci-draw-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sci-draw-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sci-draw.com/terms
- group: auth
  title: ''
  type: Security
  url: https://sci-draw.com/settings/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sci-draw.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://sci-draw.com/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SciDrawAI
- group: docs
  title: ''
  type: Documentation
  url: https://sci-draw.com/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://sci-draw.com/developers
- group: operate
  title: ''
  type: ChangeLog
  url: https://sci-draw.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://sci-draw.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://sci-draw.com/docs#quick-start
- group: docs
  title: ''
  type: APIReference
  url: https://sci-draw.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/sci-draw-com/security/sci-draw-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sci-draw-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sci-draw.com/
created: '2026-11-23'
description: SciDraw AI offers an AI‑powered scientific figure and illustration maker that creates publication‑ready graphics from a text prompt or sketch. The platform generates editable SVG and PPTX files that can be refined in PowerPoint or Illustrator, and also provides AI‑driven data visualizations with journal‑style charts. It is used by researchers, students, and educators for biomedicine, chemistry, materials science, and related fields.
image: https://sci-draw.com/og.png
jsonld:
- class_count: 7
  name: Sci Draw Com Context
  property_count: 23
  slug: sci-draw-com-context
layout: provider
modified: '2026-11-23'
name: SciDraw AI
nav: Providers
network: true
overview: 'SciDraw AI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Charts API, Credits API, Images API, and 1 more. Tagged areas include Scientific Illustration, Data Visualization, AI Tools, and Education.


  The SciDraw AI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SciDraw AI''s developer surface includes authentication, pricing, documentation, changelog, engineering blog, getting-started guide, API reference, and 22 more developer resources.'
plans:
- name: SciDraw AI Plans Pricing
  plan_count: 4
  slug: sci-draw-com-plans-pricing
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: SciDraw AI API Rules
  rule_count: 52
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 1
  slug: sci-draw-com-rules
score:
  band: developing
  composite: 49.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.05
      facet: regulatory
      mean: 18.4
      score: 25.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.12
  coverage:
    artifact_dirs: 24
    catalog_earned: 60.8
    catalog_earned_first_party: 12.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 62.1
    developer_ergonomics: 51.2
    discoverability: 64.3
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 49.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: SciDraw AI Authentication
  slug: sci-draw-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: SciDraw AI Domain Security
  slug: sci-draw-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sci-draw-com
tags:
- Scientific Illustration
- Data Visualization
- AI Tools
- Education
website: https://sci-draw.com/
---
