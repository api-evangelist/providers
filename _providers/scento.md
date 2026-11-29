---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: unknown
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: served
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    pagination_ratio: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 62.4
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Scento Compendium API Agentic Access
  operation_count: 5
  slug: scento-agentic-access
  summary_line: 5 operations
api_count: 2
apis:
- baseURL: https://www.scento.com/api/compendium/v1
  baseurl_source: declared
  description: The Contrast API from Scento Compendium API — 1 operation(s) for contrast.
  name: Scento Compendium API Contrast API
  slug: scento-contrast-api
- baseURL: https://www.scento.com/api/compendium/v1
  baseurl_source: declared
  description: The Perfume portrait API from Scento Compendium API — 1 operation(s) for perfume portrait.
  name: Scento Compendium API Perfume portrait API
  slug: scento-perfume-portrait-api
- baseURL: https://www.scento.com/api/compendium/v1
  baseurl_source: declared
  description: The Scent neighbours API from Scento Compendium API — 1 operation(s) for scent neighbours.
  name: Scento Compendium API Scent neighbours API
  slug: scento-scent-neighbours-api
- baseURL: https://www.scento.com/api/compendium/v1
  baseurl_source: declared
  description: The Search the Compendium API from Scento Compendium API — 2 operation(s) for search the compendium.
  name: Scento Compendium API Search the Compendium API
  slug: scento-search-the-compendium-api
- baseURL: https://www.scento.com
  baseurl_source: declared
  description: 'Perfume and fragrance API route: get a perfume''s notes and profile. Same answer as the MCP tool `perfume-portrait`.'
  name: Scento Compendium API Get a perfume's notes and profile API
  slug: scento-get-a-perfume-s-notes-and-profile-api
- baseURL: https://www.scento.com
  baseurl_source: declared
  description: 'Perfume and fragrance API route: search perfumes, houses and notes. Same answer as the MCP tool `perfume-search`.'
  name: Scento Compendium API Search perfumes, houses and notes API
  slug: scento-search-perfumes-houses-and-notes-api
artifact_total: 13
common:
- group: agent
  href: https://artifacts.apis.io/scento/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/scento/authentication/scento-authentication.yml
  title: ''
  type: Authentication
  url: authentication/scento-authentication.yml
- group: other
  href: https://artifacts.apis.io/scento/a2a/scento-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/scento-a2a.yml
- group: auth
  href: https://artifacts.apis.io/scento/well-known/scento-dealroom-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/scento-dealroom-security.txt
- group: build
  href: https://artifacts.apis.io/scento/integrations/scento-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/scento-integration-edges.yml
- group: start
  title: ''
  type: Login
  url: https://www.scento.com/sign-in
- group: docs
  title: ''
  type: APIReference
  url: https://www.scento.com/.well-known/api-catalog
- group: auth
  href: https://artifacts.apis.io/scento/well-known/scento-issuu-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/scento-issuu-security.txt
- group: company
  title: ''
  type: Newsroom
  url: https://www.scento.com/newsroom
- group: design
  href: https://artifacts.apis.io/scento/data-model/scento-data-model.yml
  title: ''
  type: DataModel
  url: data-model/scento-data-model.yml
- group: agent
  href: https://artifacts.apis.io/scento/agentic-access/scento-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/scento-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/scento/rules/scento-rules.yml
  title: ''
  type: Spectral
  url: rules/scento-rules.yml
- group: design
  href: https://artifacts.apis.io/scento/vocabulary/scento-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/scento-vocabulary.yml
- group: auth
  title: ''
  type: Security
  url: https://www.scento.com/privacy-policy
- group: design
  href: https://artifacts.apis.io/scento/errors/scento-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/scento-problem-types.yml
- group: design
  href: https://artifacts.apis.io/scento/conformance/scento-conformance.yml
  title: ''
  type: Conformance
  url: conformance/scento-conformance.yml
- group: agent
  href: https://artifacts.apis.io/scento/llms/scento-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/scento-llms.txt
- group: auth
  href: https://artifacts.apis.io/scento/well-known/scento-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/scento-security.txt
- group: auth
  href: https://artifacts.apis.io/scento/well-known/scento-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/scento-help-security.txt
- group: auth
  href: https://artifacts.apis.io/scento/well-known/scento-bsky-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/scento-bsky-security.txt
- group: agent
  href: https://artifacts.apis.io/scento/well-known/scento-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/scento-well-known.yml
- group: other
  href: https://artifacts.apis.io/scento/hosts/scento-hosts.yml
  title: ''
  type: Hosts
  url: hosts/scento-hosts.yml
- group: other
  href: https://artifacts.apis.io/scento/vendors/scento-vendors.yml
  title: ''
  type: Vendors
  url: vendors/scento-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.scento.com/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://help.scento.com/en/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.scento.com/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://www.scento.com/blog
- group: auth
  href: https://artifacts.apis.io/scento/security/scento-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/scento-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/scento/security/scento-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scento-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.scento.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.scento.com/developers
- group: commercial
  href: https://artifacts.apis.io/scento/terms/scento-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/scento-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/scento/privacy/scento-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/scento-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/scento/eligibility/scento-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/scento-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/scento/ai-preferences/scento-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/scento-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/scento/data-license/scento-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/scento-data-license.yml
created: '2026-10-20'
description: Europe's leading online perfume retailer for authentic designer and niche fragrances — 1,000+ scents sourced from a 200‑brand roster, offered as 2 ml, 5 ml, 8 ml decant vials and 30 ml bottles, hand‑decanted from original bottles, serving 27 European markets with tracked shipping to 26 EU countries. Founded in 2024, Scento International LTD operates from Paris, France, providing a curated fragrance experience and a subscription‑style sampling model.
image: https://www.scento.com/images/scento-luxury-niche-perfume-decants.webp
json_schemas:
- name: Folio
  property_count: 0
  slug: scento-folio
layout: provider
modified: '2026-10-20'
name: Scento Compendium API
nav: Providers
network: true
overview: 'Scento Compendium API publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Contrast API, Perfume portrait API, Scent neighbours API, and 3 more. Tagged areas include Company, E-Commerce, Fragrance, and Decant.


  The Scento Compendium API catalog on APIs.io includes 1 Spectral governance ruleset.


  Scento Compendium API''s developer surface includes authentication, API reference, support, engineering blog, documentation, and 31 more developer resources.'
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Scento Compendium API API Rules
  rule_count: 60
  severity_counts:
    error: 53
    hint: 0
    info: 6
    warn: 1
  slug: scento-rules
score:
  band: developing
  composite: 49.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.3
      facet: regulatory
      mean: 15.1
      score: 30.4
      weight: 0.15
    base: 46.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.06
  coverage:
    artifact_dirs: 29
    catalog_earned: 43.2
    catalog_earned_first_party: 0.0
    catalog_gap: 56.9
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 65.2
    contract_governance: 22.0
    contract_quality: 55.0
    developer_ergonomics: 42.1
    discoverability: 76.8
    operational_transparency: 9.5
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
      total: 6
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.4
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/scento/scento-2026-11-03T142811.png
security:
- kind: authentication
  name: Scento Compendium API Authentication
  slug: scento-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Scento Compendium API Domain Security
  slug: scento-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Scento Compendium API Vulnerability Disclosure
  slug: scento-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: scento-contrast
  slug: scento-contrast
slug: scento
tags:
- Company
- E-Commerce
- Fragrance
- Decant
website: https://www.scento.com
---
