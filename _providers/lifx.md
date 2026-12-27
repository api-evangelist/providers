---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: platform
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 16
  human_in_the_loop: 0
  name: LIFX Agentic Access
  operation_count: 19
  slug: lifx-agentic-access
  summary_line: 19 operations · 16 acting
api_count: 1
apis:
- baseURL: https://api.lifx.com/v1
  baseurl_source: declared
  description: The Color API from LIFX — 1 operation(s) for color.
  name: LIFX Color API
  phrasing_intents:
  - id: validate-color
    intent: Validate a color string
    question: Is this color string valid for LIFX?
  phrasing_ops: 1
  slug: lifx-color-api
- baseURL: https://api.lifx.com/v1
  baseurl_source: declared
  description: The Lights API from LIFX — 16 operation(s) for lights.
  name: LIFX Lights API
  phrasing_intents:
  - id: set-states
    intent: Set different states on many lights in one call
    question: Can I apply different color and power settings to several lights in a single request?
  - id: list-lights
    intent: List lights matching a selector
    question: Which LIFX lights are on right now?
  - id: clean
    intent: Run the clean effect on lights
    question: How do I make my lights pulse like a heartbeat?
  - id: cycle
    intent: Cycle a light through a list of states
    question: How do I make a single light cycle through warm and cool white?
  - id: breathe-effect
    intent: Make lights breathe in and out
    question: How do I make my lights gently pulse like breathing?
  - id: flame-effect-copy
    intent: Run the clouds animation on lights
    question: How do I make my lights swirl with a cloud animation?
  - id: flame-effect
    intent: Run the flame animation on lights
    question: How do I make my lights flicker like a flame?
  - id: morph-effect
    intent: Run the morph animation on lights
    question: How do I make my lights smoothly morph through a palette of colors?
  phrasing_ops: 16
  slug: lifx-lights-api
- baseURL: https://api.lifx.com/v1
  baseurl_source: declared
  description: The Scenes API from LIFX — 2 operation(s) for scenes.
  name: LIFX Scenes API
  phrasing_intents:
  - id: list-scenes
    intent: List my light scenes
    question: What light scenes have I saved on my LIFX account?
  - id: activate-scene
    intent: Activate a light scene
    question: How do I turn on a saved light scene?
  phrasing_ops: 2
  slug: lifx-scenes-api
artifact_total: 10
common:
- group: other
  href: https://artifacts.apis.io/lifx/capabilities/lifx-capability-edges.yml
  title: LIFX Business Capability Map
  type: CapabilityMap
  url: capabilities/lifx-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/lifx/vocabulary/lifx-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lifx-vocabulary.yml
- group: auth
  href: https://artifacts.apis.io/lifx/well-known/lifx-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lifx-status-security.txt
- group: auth
  href: https://artifacts.apis.io/lifx/well-known/lifx-lifx-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lifx-lifx-security.txt
- group: agent
  href: https://artifacts.apis.io/lifx/agentic-access/lifx-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lifx-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/lifx/rate-limits/lifx-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/lifx-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/lifx/rules/lifx-rules.yml
  title: ''
  type: Spectral
  url: rules/lifx-rules.yml
- group: agent
  href: https://artifacts.apis.io/lifx/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  title: ''
  type: Security
  url: https://www.lifx.com/pages/privacy-security-responsible-disclosure-of-security-vulnerabilities
- group: auth
  href: https://artifacts.apis.io/lifx/authentication/lifx-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lifx-authentication.yml
- group: design
  href: https://artifacts.apis.io/lifx/errors/lifx-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lifx-problem-types.yml
- group: design
  href: https://artifacts.apis.io/lifx/conformance/lifx-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lifx-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lifx/llms/lifx-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lifx-llms.txt
- group: auth
  href: https://artifacts.apis.io/lifx/well-known/lifx-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lifx-www-security.txt
- group: auth
  href: https://artifacts.apis.io/lifx/well-known/lifx-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lifx-security.txt
- group: auth
  href: https://artifacts.apis.io/lifx/well-known/lifx-security-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lifx-security-security.txt
- group: auth
  href: https://artifacts.apis.io/lifx/well-known/lifx-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lifx-app-security.txt
- group: agent
  href: https://artifacts.apis.io/lifx/well-known/lifx-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lifx-well-known.yml
- group: other
  href: https://artifacts.apis.io/lifx/hosts/lifx-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lifx-hosts.yml
- group: other
  href: https://artifacts.apis.io/lifx/vendors/lifx-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lifx-vendors.yml
- group: build
  href: https://artifacts.apis.io/lifx/packages/lifx-packages.yml
  title: ''
  type: SDKs
  url: packages/lifx-packages.yml
- group: build
  href: https://artifacts.apis.io/lifx/packages/lifx-packages.yml
  title: ''
  type: Packages
  url: packages/lifx-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.lifx.com/policies/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://support.lifx.com/hc/en-us
- group: operate
  title: ''
  type: StatusPage
  url: https://status.lifx.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lifx.com/policies/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.lifx.com/pages/press
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/LIFX
- group: auth
  href: https://artifacts.apis.io/lifx/security/lifx-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/lifx-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/lifx/security/lifx-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lifx-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lifx.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.developer.lifx.com/
- group: docs
  title: ''
  type: Documentation
  url: https://api.developer.lifx.com/llms.txt
- group: docs
  title: ''
  type: APIReference
  url: https://api.developer.lifx.com/reference/introduction.md
- group: commercial
  href: https://artifacts.apis.io/lifx/terms/lifx-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/lifx-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/lifx/privacy/lifx-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/lifx-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/lifx/eligibility/lifx-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/lifx-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/lifx/ai-preferences/lifx-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/lifx-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/lifx/data-license/lifx-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/lifx-data-license.yml
created: '2026-10-28'
description: LIFX designs and manufactures smart lighting products that can be controlled via Wi‑Fi without a hub. Their platform includes an HTTP Remote Control API for developers to integrate lighting control into applications, automations, and services. The API provides endpoints for listing lights, setting states, applying effects, and managing scenes, with authentication, rate‑limit, and error handling documentation.
image: http://www.lifx.com/cdn/shop/files/LIFX_BrandImage_T1-logo.jpg?v=1773807872
layout: provider
modified: '2026-10-28'
name: LIFX
nav: Providers
network: true
overview: 'LIFX publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Color API, Lights API, and Scenes API. Tagged areas include Smart Lighting, Wi‑Fi Bulbs, Home Automation, and Lighting Fixtures.


  The LIFX catalog on APIs.io includes 1 Spectral governance ruleset.


  LIFX''s developer surface includes authentication, support, documentation, API reference, and 35 more developer resources.'
random_paper: 35
rate_limits:
- limit_count: 1
  name: LIFX Rate Limits
  slug: lifx-rate-limits
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: LIFX API Rules
  rule_count: 48
  severity_counts:
    error: 43
    hint: 0
    info: 2
    warn: 3
  slug: lifx-rules
score:
  band: developing
  composite: 47.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.91
  coverage:
    artifact_dirs: 28
    catalog_earned: 45.8
    catalog_earned_first_party: 8.0
    catalog_gap: 69.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 22.0
    contract_quality: 59.5
    developer_ergonomics: 42.4
    discoverability: 76.8
    operational_transparency: 47.6
  previous_composite: 47.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/lifx/lifx-2026-11-03T134859.png
security:
- kind: authentication
  name: LIFX Authentication
  slug: lifx-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: LIFX Domain Security
  slug: lifx-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: LIFX Vulnerability Disclosure
  slug: lifx-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: lifx-set-light-state
  slug: lifx-set-light-state
  url: https://artifacts.apis.io/lifx/skills/lifx-set-light-state.md
slug: lifx
tags:
- Smart Lighting
- Wi‑Fi Bulbs
- Home Automation
- Lighting Fixtures
website: https://lifx.com/
---
