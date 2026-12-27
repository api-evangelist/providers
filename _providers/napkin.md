---
access_model:
  confidence: high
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
  - scopes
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
    delegated_identity: documented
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
    operation_distinctiveness: distinct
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
  score: 23.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Napkin Agentic Access
  operation_count: 3
  slug: napkin-agentic-access
  summary_line: 3 operations · 1 acting
api_count: 1
apis:
- baseURL: https://api.napkin.ai
  baseurl_source: declared
  description: Create, poll, and download programmatic visual generations.
  name: Napkin Visuals API
  phrasing_intents:
  - id: createVisualRequest
    intent: Generate visuals from text
    question: How do I turn a diagram description into an editable visual?
  - id: getVisualRequestStatus
    intent: Check a visual generation request
    question: Has my visual generation finished?
  - id: downloadVisualFile
    intent: Download a generated visual file
    question: How do I download one generated file from a visual request?
  phrasing_ops: 3
  slug: napkin-visuals-api
artifact_total: 11
collections:
- collection_type: open
  name: Napkin Visuals API
  slug: open-napkin-visuals-api
common:
- group: commercial
  href: https://artifacts.apis.io/napkin/plans/napkin-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/napkin-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/napkin/overlays/napkin-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/napkin-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/napkin/agentic-access/napkin-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/napkin-agentic-access.yml
- group: company
  title: ''
  type: Website
  url: https://www.napkin.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.napkin.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://api.napkin.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://api.napkin.ai/api/create-visual-request
- group: start
  title: ''
  type: GettingStarted
  url: https://api.napkin.ai/
- group: operate
  title: ''
  type: ChangeLog
  url: https://api.napkin.ai/docs/changelog
- group: operate
  title: ''
  type: Support
  url: https://help.napkin.ai/en/
- group: company
  title: ''
  type: Blog
  url: https://www.napkin.ai/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.napkin.ai/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://app.napkin.ai/signin
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.napkin.ai/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.napkin.ai/privacy-policy/
- group: auth
  href: https://artifacts.apis.io/napkin/authentication/napkin-authentication.yml
  title: ''
  type: Authentication
  url: authentication/napkin-authentication.yml
- group: auth
  href: https://artifacts.apis.io/napkin/scopes/napkin-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/napkin-scopes.yml
- group: design
  href: https://artifacts.apis.io/napkin/lifecycle/napkin-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/napkin-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://api.napkin.ai/docs/changelog
- group: design
  href: https://artifacts.apis.io/napkin/conventions/napkin-conventions.yml
  title: ''
  type: Conventions
  url: conventions/napkin-conventions.yml
- group: design
  href: https://artifacts.apis.io/napkin/errors/napkin-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/napkin-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/napkin/llms/napkin-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/napkin-llms.txt
- group: agent
  href: https://artifacts.apis.io/napkin/well-known/napkin-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/napkin-well-known.yml
- group: auth
  href: https://artifacts.apis.io/napkin/well-known/napkin-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/napkin-security.txt
- group: auth
  href: https://artifacts.apis.io/napkin/security/napkin-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/napkin-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://vdp.napkin.ai
- group: auth
  href: https://artifacts.apis.io/napkin/security/napkin-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/napkin-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/napkin/mcp/napkin-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/napkin-mcp.yml
- group: agent
  href: https://artifacts.apis.io/napkin/skills/napkin-generate-visual.md
  title: ''
  type: AgentSkill
  url: skills/napkin-generate-visual.md
- group: design
  href: https://artifacts.apis.io/napkin/data-model/napkin-data-model.yml
  title: ''
  type: DataModel
  url: data-model/napkin-data-model.yml
- group: design
  href: https://artifacts.apis.io/napkin/conformance/napkin-conformance.yml
  title: ''
  type: Conformance
  url: conformance/napkin-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/napkin/terms/napkin-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/napkin-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/napkin/privacy/napkin-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/napkin-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/napkin/eligibility/napkin-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/napkin-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/napkin/ai-preferences/napkin-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/napkin-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/napkin/data-license/napkin-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/napkin-data-license.yml
created: '2026-07-17'
description: 'Napkin AI turns typed or pasted text into editable visuals — diagrams, charts, icons, and infographics — and into full presentation decks, with no prompting or design skill required. Two products share one text-to-visual engine: Napkin Visuals (standalone diagrams and graphics) and Napkin Slides (beta AI presentation agent). Napkin also ships a developer API (currently a developer preview) for generating visuals programmatically: submit text, poll the asynchronous request, and download the results as SVG, PNG, or PPT. The API authenticates with account bearer tokens or an OAuth 2.0 authorization-code flow. Napkin is an AI company backed by CRV.'
finops:
- has_sources: true
  method: derived
  name: Napkin Finops
  primary_unit: person
  service_category: ''
  slug: napkin-finops
  template: false
image: https://www.napkin.ai/favicon.ico
layout: provider
modified: '2026-07-20'
name: Napkin
nav: Providers
network: true
overview: 'Napkin publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Visuals API. Tagged areas include Company, Artificial Intelligence, Visualization, Diagramming, and Infographics.


  The Napkin catalog on APIs.io includes 1 Spectral governance ruleset.


  Napkin''s developer surface includes documentation, API reference, getting-started guide, changelog, support, engineering blog, pricing, and 29 more developer resources.'
plans:
- name: Napkin Plans Pricing
  plan_count: 4
  slug: napkin-plans-pricing
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: Napkin API Rules
  rule_count: 68
  severity_counts:
    error: 66
    hint: 0
    info: 1
    warn: 1
  slug: napkin-rules
scopes:
- name: Napkin Scopes
  scope_count: 2
  slug: napkin-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: strong
  composite: 55.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.49
      facet: regulatory
      mean: 15.1
      score: 38.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.23
  coverage:
    artifact_dirs: 36
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 18.2
    contract_quality: 56.7
    developer_ergonomics: 57.6
    discoverability: 73.2
    operational_transparency: 21.4
  previous_composite: 55.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 38.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/napkin/napkin-2026-08-07T184622.png
security:
- kind: authentication
  name: Napkin Authentication
  slug: napkin-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Napkin Domain Security
  slug: napkin-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Napkin Vulnerability Disclosure
  slug: napkin-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: Generate a visual from text (Napkin API)
  slug: napkin-generate-visual
  url: https://artifacts.apis.io/napkin/skills/napkin-generate-visual.md
slug: napkin
tags:
- Company
- Artificial Intelligence
- Visualization
- Diagramming
- Infographics
- Presentations
- Content Generation
- Developer API
- Design
website: https://www.napkin.ai/
---
