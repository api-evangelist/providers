---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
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
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/cajal-technologies/security/cajal-technologies-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cajal-technologies-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cajal-technologies/security/cajal-technologies-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cajal-technologies-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://caj.al
- group: company
  title: ''
  type: Blog
  url: https://caj.al/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cajal-technologies
- group: operate
  title: ''
  type: Support
  url: https://caj.al/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://caj.al/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://caj.al/privacy
- group: auth
  title: ''
  type: Security
  url: https://caj.al/security
- group: commercial
  href: https://artifacts.apis.io/cajal-technologies/terms/cajal-technologies-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cajal-technologies-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cajal-technologies/privacy/cajal-technologies-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cajal-technologies-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cajal-technologies/eligibility/cajal-technologies-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cajal-technologies-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cajal-technologies/ai-preferences/cajal-technologies-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cajal-technologies-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cajal-technologies/data-license/cajal-technologies-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cajal-technologies-data-license.yml
created: '2026-07-17'
description: Cajal Technologies (Cajal) is a San Francisco-based Y Combinator (W26) company scaling formal verification to accelerate scientific discovery. Its multi-agent system, Tau, collaborates to discover and verify new mathematical proofs in Lean, deploying AI mathematicians across high-impact applied domains starting with quantum computing and finance. Tau verifies compiled binaries with mathematical certainty down to the machine level. Cajal also partners with frontier AI labs and research institutes to improve their systems through datasets, evals, and RL environments, and open-sources tooling such as Talos, a Wasm interpreter written in Lean designed for reasoning.
image: https://caj.al/og-image.png
layout: provider
modified: '2026-07-18'
name: Cajal Technologies
nav: Providers
network: true
overview: 'Cajal Technologies is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Formal Verification, Artificial Intelligence, Mathematics, and Lean.


  Cajal Technologies'' developer surface includes engineering blog, support, and 12 more developer resources.'
random_paper: 36
score:
  band: emerging
  composite: 14.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.48
      facet: regulatory
      mean: 15.1
      score: 18.3
      weight: 0.15
    base: 14.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.94
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 14.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cajal-technologies/cajal-technologies-2026-10-11T102643.png
security:
- kind: domain-security
  name: Cajal Technologies Domain Security
  slug: cajal-technologies-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Cajal Technologies Vulnerability Disclosure
  slug: cajal-technologies-vulnerability-disclosure
  summary_line: no policy recorded
slug: cajal-technologies
tags:
- Company
- Formal Verification
- Artificial Intelligence
- Mathematics
- Lean
- Quantum Computing
- Finance
- Developer Tools
- Research
website: https://caj.al
---
