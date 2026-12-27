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
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Australian Energy Market Commission Agentic Access
  operation_count: 9
  slug: aemc-agentic-access
  summary_line: 9 operations
api_count: 1
apis:
- baseURL: https://energy-rules.aemc.gov.au/api/v1
  baseurl_source: declared
  description: Defined terms for a rule version.
  name: Australian Energy Market Commission Glossary API
  slug: aemc-glossary-api
- baseURL: https://energy-rules.aemc.gov.au/api/v1
  baseurl_source: declared
  description: The structural tree of a rule version — chapters, parts, divisions, rules and clauses.
  name: Australian Energy Market Commission Rule Content API
  slug: aemc-rule-content-api
- baseURL: https://energy-rules.aemc.gov.au/api/v1
  baseurl_source: declared
  description: Versions of the National Electricity, Gas and Energy Retail Rules, with their published PDF and DOCX artefacts.
  name: Australian Energy Market Commission Rule Versions API
  slug: aemc-rule-versions-api
- baseURL: https://energy-rules.aemc.gov.au/api/v1
  baseurl_source: declared
  description: Full-text search within a single rule version.
  name: Australian Energy Market Commission Search API
  slug: aemc-search-api
- baseURL: https://energy-rules.aemc.gov.au/api/v1
  baseurl_source: declared
  description: Application settings exposed to the client.
  name: Australian Energy Market Commission Settings API
  slug: aemc-settings-api
artifact_total: 21
collections:
- collection_type: open
  name: AEMC Energy Rules API
  slug: open-aemc-energy-rules-openapi-derived
common:
- group: company
  title: ''
  type: Website
  url: https://www.aemc.gov.au/
- group: company
  title: ''
  type: About
  url: https://www.aemc.gov.au/about-us
- group: operate
  title: ''
  type: Contact
  url: https://www.aemc.gov.au/contact-us
- group: operate
  title: ''
  type: Support
  url: https://www.aemc.gov.au/contact-us
- group: docs
  title: ''
  type: Documentation
  url: https://www.aemc.gov.au/regulation/energy-rules
- group: start
  title: ''
  type: DataPortal
  url: https://www.aemc.gov.au/news-centre/data-portal
- group: company
  title: ''
  type: Blog
  url: https://www.aemc.gov.au/news-centre/media-releases
- group: other
  title: ''
  type: RSS
  url: https://www.aemc.gov.au/rss.xml
- group: other
  title: ''
  type: Regulation
  url: https://www.aemc.gov.au/regulation/energy-rules/national-electricity-rules
- group: other
  title: ''
  type: RuleChanges
  url: https://www.aemc.gov.au/our-work/changing-energy-rules/rule-changes
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.aemc.gov.au/terms-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.aemc.gov.au/terms-use/privacy
- group: docs
  href: https://artifacts.apis.io/aemc/openapi/_original/aemc-energy-rules-openapi-derived.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/aemc-energy-rules-openapi-derived.yml
- group: auth
  href: https://artifacts.apis.io/aemc/authentication/aemc-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aemc-authentication.yml
- group: design
  href: https://artifacts.apis.io/aemc/conventions/aemc-conventions.yml
  title: ''
  type: Conventions
  url: conventions/aemc-conventions.yml
- group: design
  href: https://artifacts.apis.io/aemc/errors/aemc-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/aemc-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/aemc/rate-limits/aemc-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/aemc-rate-limits.yml
- group: build
  href: https://artifacts.apis.io/aemc/examples/_index.yml
  title: ''
  type: Examples
  url: examples/_index.yml
- group: design
  href: https://artifacts.apis.io/aemc/data-model/aemc-data-model.yml
  title: ''
  type: DataModel
  url: data-model/aemc-data-model.yml
- group: design
  href: https://artifacts.apis.io/aemc/lifecycle/aemc-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/aemc-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/aemc/changelog/aemc-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/aemc-changelog.yml
- group: design
  href: https://artifacts.apis.io/aemc/conformance/aemc-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aemc-conformance.yml
- group: agent
  href: https://artifacts.apis.io/aemc/mcp/aemc-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/aemc-mcp.yml
- group: agent
  href: https://artifacts.apis.io/aemc/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/aemc/overlays/aemc-energy-rules-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/aemc-energy-rules-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/aemc/llms/aemc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aemc-llms.txt
- group: agent
  href: https://artifacts.apis.io/aemc/agentic-access/aemc-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/aemc-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/aemc/security/aemc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aemc-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/aemc/terms/aemc-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/aemc-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/aemc/privacy/aemc-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aemc-privacy-policy.yml
created: '2026-07-27'
description: The Australian Energy Market Commission (AEMC) is the independent statutory rule maker for Australia's energy markets, established in 2005 and based in Sydney. It makes and amends the National Electricity Rules, National Gas Rules and National Energy Retail Rules, conducts market reviews, and advises the Energy and Climate Change Ministerial Council. It sits upstream of every other body in the Australian energy value chain — it writes the obligations that AEMO operates, that the AER enforces, and that retailers and networks must meet — but it operates no market systems and holds no consumer data itself. AEMC publishes no developer portal, no documented API, no OpenAPI and no open data product, and the corporate Drupal site at www.aemc.gov.au returns 404 for /api, /openapi.json, /swagger.json, /api-docs, /jsonapi and /graphql. It does, however, run one real machine-readable surface that it does not advertise — the Energy Rules application at energy-rules.aemc.gov.au is backed
  by an undocumented, entirely anonymous JSON API at /api/v1 that serves the full versioned text of all three rule books — 304 versions of the National Electricity Rules, 115 of the National Gas Rules and 65 of the National Energy Retail Rules — with a table of contents, per-clause content, full-text search, a complete defined-terms glossary and links to every published PDF and DOCX. That API is captured here as a derived OpenAPI built from AEMC's own production JavaScript bundle plus live probes. The other finding that matters is regulatory rather than technical — on 18 December 2025 the AEMC made a final rule giving all consumers and their AEMO-accredited representatives a right to real-time data from smart meters, with AEMO required to publish the technical procedures by 30 November 2026 and the meter obligation commencing 30 November 2028 — a mandate designated but not live, and separate from the Consumer Data Right, which is administered by Treasury, the ACCC and the Data Standards
  Body, with retailers as primary and AEMO as secondary data holder. AEMC is not a CDR data holder.
examples:
- key_count: 1
  name: Australian Energy Market Commission Energy Rules Getglossarymenu
  slug: aemc-energy-rules-getGlossaryMenu
- key_count: 3
  name: Australian Energy Market Commission Energy Rules Getglossaryterm
  slug: aemc-energy-rules-getGlossaryTerm
- key_count: 2
  name: Australian Energy Market Commission Energy Rules Getrulecontent
  slug: aemc-energy-rules-getRuleContent
- key_count: 3
  name: Australian Energy Market Commission Energy Rules Getruletableofcontents
  slug: aemc-energy-rules-getRuleTableOfContents
- key_count: 1
  name: Australian Energy Market Commission Energy Rules Listglossarytermsbyletter A
  slug: aemc-energy-rules-listGlossaryTermsByLetter-a
- key_count: 3
  name: Australian Energy Market Commission Energy Rules Listruleversions Ner
  slug: aemc-energy-rules-listRuleVersions-ner
- key_count: 2
  name: Australian Energy Market Commission Energy Rules Searchruleversion
  slug: aemc-energy-rules-searchRuleVersion
image: https://www.aemc.gov.au/sites/default/files/AEMC_RGB_Favicon_swirl_STRONG_512x512px.png
layout: provider
modified: '2026-09-16'
name: Australian Energy Market Commission
nav: Providers
network: true
overview: 'Australian Energy Market Commission publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Glossary API, Rule Content API, Rule Versions API, and 2 more. Tagged areas include Energy, Australia, Energy Markets, Electricity, and Gas.


  The Australian Energy Market Commission catalog on APIs.io includes 1 Spectral governance ruleset.


  Australian Energy Market Commission''s developer surface includes support, documentation, engineering blog, authentication, code examples, changelog, and 24 more developer resources.'
random_paper: 6
rate_limits:
- limit_count: 0
  name: Australian Energy Market Commission Rate Limits
  slug: aemc-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Australian Energy Market Commission API Rules
  rule_count: 54
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 1
  slug: aemc-rules
score:
  band: thin
  composite: 29.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.53
      facet: regulatory
      mean: 13.2
      score: 16.7
      weight: 0.15
    base: 28.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.34
  coverage:
    artifact_dirs: 27
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 18.2
    contract_quality: 18.2
    developer_ergonomics: 39.0
    discoverability: 73.2
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 29.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 5
      marker_coverage: 100.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 16.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: Australian Energy Market Commission Authentication
  slug: aemc-authentication
  summary_line: none · 0 schemes
- kind: domain-security
  name: Australian Energy Market Commission Domain Security
  slug: aemc-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: Look up a rule in the current Australian energy rules
  slug: aemc-look-up-current-rule
  url: https://artifacts.apis.io/aemc/skills/aemc-look-up-current-rule.md
- name: Search the energy rules and resolve defined terms
  slug: aemc-search-rules-and-resolve-terms
  url: https://artifacts.apis.io/aemc/skills/aemc-search-rules-and-resolve-terms.md
- name: Track energy rule versions over time
  slug: aemc-track-rule-versions-over-time
  url: https://artifacts.apis.io/aemc/skills/aemc-track-rule-versions-over-time.md
slug: aemc
tags:
- Energy
- Australia
- Energy Markets
- Electricity
- Gas
- Utilities
- Regulations
- Smart Metering
- Consumer Data Right
- Government
- Legal
- Rules
website: https://www.aemc.gov.au/
---
