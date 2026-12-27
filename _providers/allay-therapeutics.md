---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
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
    markdown_negotiation: na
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'The public WordPress REST API (wp-json) of the Allay Therapeutics website at www.allaytx.com: the route index of the site''s content management system, catalogued as one site surface rather than as sep'
  name: Allay Therapeutics Website (WordPress REST)
  slug: allaytx-com-website-wordpress-rest
artifact_total: 6
common:
- group: other
  href: https://artifacts.apis.io/allay-therapeutics/overlays/allay-therapeutics-content-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/allay-therapeutics-content-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.allaytx.com/
- group: company
  title: ''
  type: About
  url: https://www.allaytx.com/about-us/
- group: other
  title: ''
  type: Science
  url: https://www.allaytx.com/our-science/
- group: other
  title: ''
  type: Pipeline
  url: https://www.allaytx.com/pipeline/
- group: company
  title: ''
  type: News
  url: https://www.allaytx.com/news/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.allaytx.com/feed/
- group: company
  title: ''
  type: Careers
  url: https://www.allaytx.com/careers/
- group: operate
  title: ''
  type: Contact
  url: https://www.allaytx.com/contact-us/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.allaytx.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.allaytx.com/privacy-policy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/allaytx/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/allaytx
- group: other
  title: ''
  type: SecondaryMarket
  url: https://www.nasdaqprivatemarket.com/
- group: auth
  href: https://artifacts.apis.io/allay-therapeutics/authentication/allay-therapeutics-authentication.yml
  title: ''
  type: Authentication
  url: authentication/allay-therapeutics-authentication.yml
- group: design
  href: https://artifacts.apis.io/allay-therapeutics/conventions/allay-therapeutics-conventions.yml
  title: ''
  type: Conventions
  url: conventions/allay-therapeutics-conventions.yml
- group: design
  href: https://artifacts.apis.io/allay-therapeutics/conformance/allay-therapeutics-conformance.yml
  title: ''
  type: Conformance
  url: conformance/allay-therapeutics-conformance.yml
- group: design
  href: https://artifacts.apis.io/allay-therapeutics/errors/allay-therapeutics-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/allay-therapeutics-problem-types.yml
- group: design
  href: https://artifacts.apis.io/allay-therapeutics/lifecycle/allay-therapeutics-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/allay-therapeutics-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/allay-therapeutics/data-model/allay-therapeutics-data-model.yml
  title: ''
  type: DataModel
  url: data-model/allay-therapeutics-data-model.yml
- group: agent
  href: https://artifacts.apis.io/allay-therapeutics/well-known/allay-therapeutics-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/allay-therapeutics-well-known.yml
- group: auth
  href: https://artifacts.apis.io/allay-therapeutics/security/allay-therapeutics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/allay-therapeutics-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/allay-therapeutics/llms/allay-therapeutics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/allay-therapeutics-llms.txt
- group: agent
  href: https://artifacts.apis.io/allay-therapeutics/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/allay-therapeutics/terms/allay-therapeutics-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/allay-therapeutics-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/allay-therapeutics/privacy/allay-therapeutics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/allay-therapeutics-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/allay-therapeutics/eligibility/allay-therapeutics-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/allay-therapeutics-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/allay-therapeutics/data-license/allay-therapeutics-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/allay-therapeutics-data-license.yml
created: '2026-08-06'
description: Allay Therapeutics is a clinical-stage biopharmaceutical company with operations in San Jose, California and Singapore, developing ultra-sustained, non-opioid analgesic products for post-surgical pain management. Its platform is a tunable drug-biopolymer architecture that pairs validated non-opioid analgesics with dissolvable biopolymers to release pain relief at a targeted surgical site over weeks rather than days, and can be tuned for constant release (chronic pain such as osteoarthritis) or pulsed release (cyclic pain such as gout). Lead candidate ATX-101 is a bupivacaine-based implant placed directly at the surgical site during total knee replacement (TKA), targeting the three-day to two-week analgesia gap that drives breakthrough pain and opioid use; it holds FDA Breakthrough Therapy Designation and entered a pivotal Phase 2b registration trial with first patients dosed in 2025. Additional programs (ATX-201, ATX-301, ATX-401, ATX-501) span new formulations, injectables,
  additional clinical indications and on-demand anesthetic delivery. The company raised a $57.5M Series D plus a venture debt line in 2025 and has a development and commercialization agreement with Maruishi Pharmaceutical for Japan. It is a therapeutics developer, not a software company, and publishes no developer program, API, SDK, or machine-readable interface.
image: https://www.allaytx.com/wp-content/uploads/2021/04/brand-allay.png
layout: provider
modified: '2026-08-06'
name: Allay Therapeutics
nav: Providers
network: true
overview: 'Allay Therapeutics publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Pharmaceuticals, Pain Management, and Drug Delivery.


  Allay Therapeutics'' developer surface includes product news, authentication, and 26 more developer resources.'
random_paper: 33
score:
  band: emerging
  composite: 17.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.72
      facet: regulatory
      mean: 12.1
      score: 16.9
      weight: 0.15
    base: 16.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.65
  coverage:
    artifact_dirs: 23
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 22.7
    discoverability: 58.9
    operational_transparency: 0.0
  previous_composite: 17.7
  provenance:
    conformance: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 16.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/allay-therapeutics/allay-therapeutics-2026-08-07T161209.png
security:
- kind: authentication
  name: Allay Therapeutics Authentication
  slug: allay-therapeutics-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Allay Therapeutics Domain Security
  slug: allay-therapeutics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Read the Allay Therapeutics pipeline and science pages
  slug: allay-therapeutics-read-pipeline-and-science
  url: https://artifacts.apis.io/allay-therapeutics/skills/allay-therapeutics-read-pipeline-and-science.md
- name: Search Allay Therapeutics content and resolve a hit
  slug: allay-therapeutics-search-and-resolve
  url: https://artifacts.apis.io/allay-therapeutics/skills/allay-therapeutics-search-and-resolve.md
- name: Track Allay Therapeutics press releases
  slug: allay-therapeutics-track-press-releases
  url: https://artifacts.apis.io/allay-therapeutics/skills/allay-therapeutics-track-press-releases.md
slug: allay-therapeutics
tags:
- Company
- Biotechnology
- Pharmaceuticals
- Pain Management
- Drug Delivery
- Non-Opioid
- Clinical Stage
- Health
- Life Sciences
- Content API
website: https://www.allaytx.com/
---
