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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: 3DLOOK Agentic Access
  operation_count: 1
  slug: 3d-look-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- description: REST API for body composition and health/fitness insights - body measurements, weight prediction, BMI/body-fat/BMR, 3D model prediction, and 2D/3D body-progress comparison, with subscription usage tra
  name: FitXpress API
  slug: fitxpress-api
- baseURL: https://saia.3dlook.me/
  baseurl_source: declared
  description: The Persons API from 3DLOOK, for persons.
  name: 3DLOOK Persons API
  slug: 3d-look-persons-api
- baseURL: https://saia.3dlook.me/
  baseurl_source: declared
  description: The rest-auth API from 3DLOOK, for rest-auth.
  name: 3DLOOK Rest Auth API
  slug: 3d-look-rest-auth-api
artifact_total: 9
common:
- group: design
  href: https://artifacts.apis.io/3d-look/vocabulary/3d-look-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/3d-look-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/3d-look/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/3d-look/data-model/3d-look-data-model.yml
  title: ''
  type: DataModel
  url: data-model/3d-look-data-model.yml
- group: agent
  href: https://artifacts.apis.io/3d-look/agentic-access/3d-look-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/3d-look-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/3d-look/rules/3d-look-rules.yml
  title: ''
  type: Spectral
  url: rules/3d-look-rules.yml
- group: design
  href: https://artifacts.apis.io/3d-look/conformance/3d-look-conformance.yml
  title: ''
  type: Conformance
  url: conformance/3d-look-conformance.yml
- group: other
  href: https://artifacts.apis.io/3d-look/hosts/3d-look-hosts.yml
  title: ''
  type: Hosts
  url: hosts/3d-look-hosts.yml
- group: build
  href: https://artifacts.apis.io/3d-look/integrations/3d-look-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/3d-look-integration-edges.yml
- group: commercial
  href: https://artifacts.apis.io/3d-look/plans/3d-look-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/3d-look-plans-pricing.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://3dlook.ai/feed/
- group: company
  title: ''
  type: Website
  url: https://3dlook.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://saia.3dlook.me/docs/
- group: docs
  title: ''
  type: Documentation
  url: https://saia.3dlook.me/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://saia.3dlook.me/docs/perfectfit.html
- group: commercial
  title: ''
  type: Pricing
  url: https://3dlook.ai/pricing/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://3dlook.ai/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://3dlook.ai/terms-and-policies/
- group: operate
  title: ''
  type: Support
  url: https://3dlook.ai/contact-us/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/3dlook-me
- group: auth
  href: https://artifacts.apis.io/3d-look/authentication/3d-look-authentication.yml
  title: ''
  type: Authentication
  url: authentication/3d-look-authentication.yml
- group: build
  href: https://artifacts.apis.io/3d-look/packages/3d-look-packages.yml
  title: ''
  type: Packages
  url: packages/3d-look-packages.yml
- group: build
  href: https://artifacts.apis.io/3d-look/packages/3d-look-packages.yml
  title: ''
  type: SDKs
  url: packages/3d-look-packages.yml
- group: design
  href: https://artifacts.apis.io/3d-look/components/3d-look-components.yml
  title: ''
  type: Components
  url: components/3d-look-components.yml
- group: design
  href: https://artifacts.apis.io/3d-look/errors/3d-look-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/3d-look-error-codes.yml
- group: design
  href: https://artifacts.apis.io/3d-look/conventions/3d-look-conventions.yml
  title: ''
  type: Conventions
  url: conventions/3d-look-conventions.yml
- group: agent
  href: https://artifacts.apis.io/3d-look/mcp/3d-look-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/3d-look-mcp.yml
- group: design
  href: https://artifacts.apis.io/3d-look/lifecycle/3d-look-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/3d-look-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/3d-look/security/3d-look-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/3d-look-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/3d-look/llms/3d-look-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/3d-look-llms.txt
- group: other
  href: https://artifacts.apis.io/3d-look/privacy/3d-look-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/3d-look-privacy-policy.yml
created: '2026-07-17'
description: '3DLOOK is an AI-powered body measurement and mobile body-scanning company whose computer-vision technology extracts 80+ accurate body measurements and 3D body models from just two smartphone photos. It offers two developer products: SAIA Perfect Fit / Mobile Tailor (a made-to-measure and size-recommendation API for apparel, uniforms, and on-demand manufacturing) and FitXpress (a body-composition and health/fitness insights API delivering weight prediction, BMI, body-fat, BMR, and 2D/3D body-progress visualization). Both expose REST APIs with API-key authentication, a JavaScript SDK, native iOS and Android capture SDKs, and embeddable photo-capture and measurement widgets.'
image: https://3dlook.ai/wp-content/uploads/2024/12/fitxpress.jpg
layout: provider
modified: '2026-10-06'
name: 3DLOOK
nav: Providers
network: true
overview: '3DLOOK publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Persons API, Rest Auth API, and 1 more. Tagged areas include Company, Body Measurement, Computer Vision, Artificial Intelligence, and Apparel.


  The 3DLOOK catalog on APIs.io includes 1 Spectral governance ruleset.


  3DLOOK''s developer surface includes documentation, API reference, pricing, support, authentication, and 25 more developer resources.'
plans:
- name: 3DLOOK Plans Pricing
  plan_count: 3
  slug: 3d-look-plans-pricing
random_paper: 33
rules:
- authorship: generated
  effective_rule_count: 68
  extends:
  - spectral:oas
  name: 3DLOOK API Rules
  rule_count: 27
  severity_counts:
    error: 25
    hint: 0
    info: 1
    warn: 1
  slug: 3d-look-rules
score:
  band: developing
  composite: 42.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.2
      facet: regulatory
      mean: 12.1
      score: 13.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.37
  coverage:
    artifact_dirs: 30
    catalog_earned: 54.8
    catalog_earned_first_party: 12.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 22.0
    contract_quality: 46.3
    developer_ergonomics: 48.3
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 42.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 13.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/3d-look/3d-look-2026-07-25T181146.png
security:
- kind: authentication
  name: 3DLOOK Authentication
  slug: 3d-look-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: 3DLOOK Domain Security
  slug: 3d-look-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: 3d-look-auth-jwt-flow
  slug: 3d-look-auth-jwt-flow
  url: https://artifacts.apis.io/3d-look/skills/3d-look-auth-jwt-flow.md
slug: 3d-look
tags:
- Company
- Body Measurement
- Computer Vision
- Artificial Intelligence
- Apparel
- Fashion Technology
- Health and Fitness
- Sizing
- 3D Body Scanning
- SDK
website: https://3dlook.ai/
---
