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
  - rate-limits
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
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 8.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 496
  human_in_the_loop: 17
  name: Microsoft Xbox Agentic Access
  operation_count: 762
  slug: microsoft-xbox-agentic-access
  summary_line: 762 operations · 496 acting · 17 human-in-the-loop
api_count: 2
apis:
- description: Xbox Live Services provides APIs for achievements, leaderboards, multiplayer, matchmaking, social features, presence, and cloud saves. Game developers can integrate Xbox Live features for player ident
  name: Xbox Live Services API
  slug: xbox-live-api
- description: Azure PlayFab provides a complete backend platform for games with APIs for player authentication, data management, economy and commerce, multiplayer servers, analytics, and LiveOps. It supports real-t
  name: Azure PlayFab API
  slug: playfab-api
artifact_total: 14
common:
- group: agent
  href: https://artifacts.apis.io/microsoft-xbox/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-xbox/agentic-access/microsoft-xbox-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/microsoft-xbox-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/microsoft-xbox/rules/microsoft-xbox-rules.yml
  title: ''
  type: Spectral
  url: rules/microsoft-xbox-rules.yml
- group: design
  href: https://artifacts.apis.io/microsoft-xbox/json-ld/microsoft-xbox-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/microsoft-xbox-context.jsonld
- group: design
  href: https://artifacts.apis.io/microsoft-xbox/vocabulary/microsoft-xbox-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/microsoft-xbox-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/microsoft-xbox/data-model/microsoft-xbox-data-model.yml
  title: ''
  type: DataModel
  url: data-model/microsoft-xbox-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.microsoft.com/en-us/trust-center
- group: auth
  href: https://artifacts.apis.io/microsoft-xbox/authentication/microsoft-xbox-authentication.yml
  title: ''
  type: Authentication
  url: authentication/microsoft-xbox-authentication.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.playfab.com/
- group: design
  href: https://artifacts.apis.io/microsoft-xbox/lifecycle/microsoft-xbox-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/microsoft-xbox-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/microsoft-xbox/errors/microsoft-xbox-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/microsoft-xbox-problem-types.yml
- group: design
  href: https://artifacts.apis.io/microsoft-xbox/conformance/microsoft-xbox-conformance.yml
  title: ''
  type: Conformance
  url: conformance/microsoft-xbox-conformance.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-xbox/llms/microsoft-xbox-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/microsoft-xbox-llms.txt
- group: auth
  href: https://artifacts.apis.io/microsoft-xbox/well-known/microsoft-xbox-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/microsoft-xbox-www-security.txt
- group: auth
  href: https://artifacts.apis.io/microsoft-xbox/well-known/microsoft-xbox-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/microsoft-xbox-security.txt
- group: agent
  href: https://artifacts.apis.io/microsoft-xbox/well-known/microsoft-xbox-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/microsoft-xbox-well-known.yml
- group: other
  href: https://artifacts.apis.io/microsoft-xbox/hosts/microsoft-xbox-hosts.yml
  title: ''
  type: Hosts
  url: hosts/microsoft-xbox-hosts.yml
- group: other
  href: https://artifacts.apis.io/microsoft-xbox/vendors/microsoft-xbox-vendors.yml
  title: ''
  type: Vendors
  url: vendors/microsoft-xbox-vendors.yml
- group: build
  href: https://artifacts.apis.io/microsoft-xbox/packages/microsoft-xbox-packages.yml
  title: ''
  type: SDKs
  url: packages/microsoft-xbox-packages.yml
- group: build
  href: https://artifacts.apis.io/microsoft-xbox/packages/microsoft-xbox-packages.yml
  title: ''
  type: Packages
  url: packages/microsoft-xbox-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://www.microsoft.com/security
- group: other
  title: ''
  type: Leadership
  url: https://news.microsoft.com/leadership
- group: company
  title: ''
  type: Blog
  url: https://techcommunity.microsoft.com/category/azure/blog/azurenetworkingblog
- group: start
  title: ''
  type: GettingStarted
  url: https://learn.microsoft.com/en-us/adaptive-cards/sdk/rendering-cards/android/getting-started
- group: auth
  href: https://artifacts.apis.io/microsoft-xbox/security/microsoft-xbox-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/microsoft-xbox-trust-center.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-xbox/plans/microsoft-xbox-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/microsoft-xbox-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/microsoft-xbox/rate-limits/microsoft-xbox-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/microsoft-xbox-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-xbox/finops/microsoft-xbox-finops.yml
  title: ''
  type: FinOps
  url: finops/microsoft-xbox-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.microsoft.com/
- group: docs
  title: ''
  type: Documentation
  url: https://learn.microsoft.com/en-us/gaming/playfab/
- group: docs
  title: ''
  type: APIReference
  url: https://learn.microsoft.com/en-us/rest/api/playfab/
- group: operate
  title: ''
  type: ChangeLog
  url: https://learn.microsoft.com/en-us/gaming/playfab/release-notes/
- group: operate
  title: ''
  type: HelpCenter
  url: https://learn.microsoft.com/en-us/gaming/playfab/pricing/support
- group: commercial
  title: ''
  type: Pricing
  url: https://learn.microsoft.com/en-us/gaming/playfab/pricing/pricing-overview
- group: auth
  href: https://artifacts.apis.io/microsoft-xbox/security/microsoft-xbox-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/microsoft-xbox-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-xbox/security/microsoft-xbox-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/microsoft-xbox-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/showcase/xbox
- group: start
  title: ''
  type: Portal
  url: https://developer.microsoft.com/en-us/games/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/PlayFab
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.microsoft.com/en-us/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://privacy.microsoft.com/en-us/privacystatement
- group: operate
  title: ''
  type: Support
  url: https://support.microsoft.com/
- group: commercial
  href: https://artifacts.apis.io/microsoft-xbox/terms/microsoft-xbox-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/microsoft-xbox-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/microsoft-xbox/privacy/microsoft-xbox-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/microsoft-xbox-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/microsoft-xbox/compliance/microsoft-xbox-compliance.yml
  title: ''
  type: Attestations
  url: compliance/microsoft-xbox-compliance.yml
- group: other
  href: https://artifacts.apis.io/microsoft-xbox/eligibility/microsoft-xbox-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/microsoft-xbox-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/microsoft-xbox/ai-preferences/microsoft-xbox-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/microsoft-xbox-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-xbox/data-license/microsoft-xbox-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/microsoft-xbox-data-license.yml
created: '2024-01-01'
description: 'Microsoft Xbox provides the game-developer API surface behind the Xbox platform: Xbox services (Xbox Live) RESTful endpoints for achievements, profiles, presence, social and multiplayer documented in the Microsoft Game Development Kit, and Azure PlayFab, a backend-as-a-service for games with authentication, economy, data, leaderboards, matchmaking, multiplayer servers and LiveOps APIs.'
finops:
- has_sources: false
  method: generated
  name: Microsoft Xbox Finops
  primary_unit: request
  service_category: API
  slug: microsoft-xbox-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/microsoft-xbox.png
jsonld:
- class_count: 120
  name: Microsoft Xbox Context
  property_count: 189
  slug: microsoft-xbox-context
layout: provider
modified: '2026-11-12'
name: Microsoft Xbox
nav: Providers
network: true
overview: 'Microsoft Xbox is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Gaming, Microsoft, PlayFab, Xbox, and Xbox Live.


  The Microsoft Xbox catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Microsoft Xbox''s developer surface includes authentication, engineering blog, getting-started guide, documentation, API reference, changelog, pricing, and 41 more developer resources.'
plans:
- name: Microsoft Xbox Plans Pricing
  plan_count: 5
  slug: microsoft-xbox-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 8
  name: Microsoft Xbox Rate Limits
  slug: microsoft-xbox-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Microsoft Xbox API Rules
  rule_count: 53
  severity_counts:
    error: 45
    hint: 0
    info: 2
    warn: 6
  slug: microsoft-xbox-rules
score:
  band: strong
  composite: 57.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    base: 54.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.61
  coverage:
    artifact_dirs: 33
    catalog_earned: 77.8
    catalog_earned_first_party: 24.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 22.0
    contract_quality: 17.5
    developer_ergonomics: 64.5
    discoverability: 85.7
    operational_transparency: 71.4
  previous_composite: 57.6
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/microsoft-xbox/microsoft-xbox-2026-06-20T185546.png
security:
- kind: authentication
  name: Microsoft Xbox Authentication
  slug: microsoft-xbox-authentication
  summary_line: apiKey · 4 schemes
- kind: domain-security
  name: Microsoft Xbox Domain Security
  slug: microsoft-xbox-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Microsoft Xbox Vulnerability Disclosure
  slug: microsoft-xbox-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Microsoft Xbox Trust Center
  slug: microsoft-xbox-trust-center
  summary_line: GDPR
skill_count: 2
skills:
- name: playfab-economy-purchase
  slug: microsoft-xbox-economy-purchase
  url: https://artifacts.apis.io/microsoft-xbox/skills/microsoft-xbox-economy-purchase.md
- name: playfab-player-login-and-data
  slug: microsoft-xbox-player-login-and-data
  url: https://artifacts.apis.io/microsoft-xbox/skills/microsoft-xbox-player-login-and-data.md
slug: microsoft-xbox
tags:
- Gaming
- Microsoft
- PlayFab
- Xbox
- Xbox Live
- Video Games
website: https://www.microsoft.com/
---
