---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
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
    auth_clarity: bearer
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The LatticaAI platform API for deploying and operating encrypted workloads. An RPC-style HTTPS surface rooted at https://api.lattica.ai/api/, authenticated with a Bearer token, covering account and fi
  name: Lattica Platform API
  slug: platform
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/lattica/plans/lattica-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lattica-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/lattica/security/lattica-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lattica-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.lattica.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.lattica.ai/documentation.html
- group: docs
  title: ''
  type: Documentation
  url: https://platformdocs.lattica.ai/
- group: start
  title: ''
  type: GettingStarted
  url: https://platformdocs.lattica.ai/how-to-guides/client-installation.md
- group: start
  title: ''
  type: SignUp
  url: https://console.lattica.ai/
- group: operate
  title: ''
  type: Support
  url: https://www.lattica.ai/contact.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Lattica-ai
- group: commercial
  title: ''
  type: Pricing
  url: https://platformdocs.lattica.ai/conceptual-guide/pricing.md
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.lattica.ai/terms-of-use.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lattica.ai/privacy-policy.html
- group: company
  title: ''
  type: Blog
  url: https://www.lattica.ai/news.html
- group: other
  title: ''
  type: WhitePaper
  url: https://www.lattica.ai/assets/docs/lattica-fhe-technical-whitepaper.pdf
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/lattica/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/latticaai
- group: build
  href: https://artifacts.apis.io/lattica/packages/lattica-packages.yml
  title: ''
  type: Packages
  url: packages/lattica-packages.yml
- group: build
  href: https://artifacts.apis.io/lattica/packages/lattica-packages.yml
  title: ''
  type: SDKs
  url: packages/lattica-packages.yml
- group: agent
  href: https://artifacts.apis.io/lattica/llms/lattica-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lattica-llms.txt
- group: agent
  href: https://artifacts.apis.io/lattica/well-known/lattica-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lattica-well-known.yml
- group: design
  href: https://artifacts.apis.io/lattica/conventions/lattica-conventions.yml
  title: ''
  type: Conventions
  url: conventions/lattica-conventions.yml
- group: auth
  href: https://artifacts.apis.io/lattica/authentication/lattica-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lattica-authentication.yml
- group: design
  href: https://artifacts.apis.io/lattica/lifecycle/lattica-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/lattica-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/lattica/conformance/lattica-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lattica-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lattica/mcp/lattica-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/lattica-mcp.yml
- group: design
  href: https://artifacts.apis.io/lattica/data-model/lattica-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lattica-data-model.yml
- group: commercial
  href: https://artifacts.apis.io/lattica/terms/lattica-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/lattica-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/lattica/privacy/lattica-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/lattica-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/lattica/eligibility/lattica-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/lattica-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/lattica/ai-preferences/lattica-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/lattica-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/lattica/data-license/lattica-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/lattica-data-license.yml
created: '2026-07-17'
description: LatticaAI is an Israeli privacy-technology company building Fully Homomorphic Encryption (FHE) as a service, letting AI inference and database queries run on encrypted data at cloud scale with zero plaintext exposure. Lattica builds the full stack — the cryptography, a compiler that turns models into homomorphic-ready pipelines, and a GPU-accelerated FHE runtime called the Encrypted Execution Layer. Service providers deploy models and vector databases as workloads; end users query them through a Query Client that encrypts input on-device and decrypts results locally, so the server only ever sees ciphertext. HEAL (Homomorphic Encryption Abstraction Layer) bridges the FHE software stack to acceleration hardware.
image: https://www.lattica.ai/assets/logo/White%20logo%20-%20no%20background.svg
layout: provider
modified: '2026-07-19'
name: Lattica
nav: Providers
network: true
overview: 'Lattica is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Privacy, Fully Homomorphic Encryption, Encryption, and Confidential Computing.


  Lattica''s developer surface includes documentation, getting-started guide, signup flow, support, pricing, engineering blog, authentication, and 24 more developer resources.'
plans:
- name: Lattica Plans Pricing
  plan_count: 0
  slug: lattica-plans-pricing
random_paper: 18
score:
  band: thin
  composite: 29.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 29.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.71
  coverage:
    artifact_dirs: 21
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 55.8
    discoverability: 73.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - israel
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 29.7
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lattica/lattica-2026-07-25T224607.png
security:
- kind: authentication
  name: Lattica Authentication
  slug: lattica-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Lattica Domain Security
  slug: lattica-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: lattica
tags:
- Company
- Privacy
- Fully Homomorphic Encryption
- Encryption
- Confidential Computing
- Artificial Intelligence
- Machine Learning
- Inference
- Vector Search
- Security
website: https://www.lattica.ai/
---
