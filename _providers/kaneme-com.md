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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: full
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 56.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 30
  human_in_the_loop: 0
  name: Kaneme Agentic Access
  operation_count: 48
  slug: kaneme-com-agentic-access
  summary_line: 48 operations · 30 acting
api_count: 1
apis:
- baseURL: https://kaneme.com
  baseurl_source: declared
  description: The Certificat API from Kaneme — 3 operation(s) for certificat.
  name: Kaneme Certificat API
  slug: kaneme-com-certificat-api
- baseURL: https://kaneme.com
  baseurl_source: declared
  description: The Compte API from Kaneme — 3 operation(s) for compte.
  name: Kaneme Compte API
  slug: kaneme-com-compte-api
- baseURL: https://kaneme.com
  baseurl_source: declared
  description: The Écriture API from Kaneme — 2 operation(s) for écriture.
  name: Kaneme Écriture API
  slug: kaneme-com-criture-api
- baseURL: https://kaneme.com
  baseurl_source: declared
  description: The Cycle de vie API from Kaneme — 2 operation(s) for cycle de vie.
  name: Kaneme Cycle de vie API
  slug: kaneme-com-cycle-de-vie-api
- baseURL: https://kaneme.com
  baseurl_source: declared
  description: The Documents API from Kaneme — 2 operation(s) for documents.
  name: Kaneme Documents API
  slug: kaneme-com-documents-api
- baseURL: https://kaneme.com
  baseurl_source: declared
  description: The Mesure API from Kaneme — 7 operation(s) for mesure.
  name: Kaneme Mesure API
  slug: kaneme-com-mesure-api
- baseURL: https://kaneme.com
  baseurl_source: declared
  description: The Projets API from Kaneme — 3 operation(s) for projets.
  name: Kaneme Projets API
  slug: kaneme-com-projets-api
- baseURL: https://kaneme.com
  baseurl_source: declared
  description: The Voix API from Kaneme — 18 operation(s) for voix.
  name: Kaneme Voix API
  slug: kaneme-com-voix-api
artifact_total: 22
common:
- group: other
  href: https://artifacts.apis.io/kaneme-com/capabilities/kaneme-com-capability-edges.yml
  title: Kaneme Business Capability Map
  type: CapabilityMap
  url: capabilities/kaneme-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/kaneme-com/agentic-access/kaneme-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/kaneme-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/kaneme-com/plans/kaneme-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kaneme-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/kaneme-com/rules/kaneme-com-rules.yml
  title: ''
  type: Spectral
  url: rules/kaneme-com-rules.yml
- group: design
  href: https://artifacts.apis.io/kaneme-com/json-ld/kaneme-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/kaneme-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/kaneme-com/vocabulary/kaneme-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/kaneme-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/kaneme-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/kaneme-com/data-model/kaneme-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/kaneme-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/kaneme-com/conventions/kaneme-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/kaneme-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/kaneme-com/conventions/kaneme-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/kaneme-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/kaneme-com/security/kaneme-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/kaneme-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/kaneme-com/authentication/kaneme-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kaneme-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/kaneme-com/errors/kaneme-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/kaneme-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/kaneme-com/conformance/kaneme-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kaneme-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/kaneme-com/llms/kaneme-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kaneme-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/kaneme-com/well-known/kaneme-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/kaneme-com-security.txt
- group: agent
  href: https://artifacts.apis.io/kaneme-com/well-known/kaneme-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kaneme-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/kaneme-com/hosts/kaneme-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kaneme-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/kaneme-com/vendors/kaneme-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kaneme-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/kaneme-com/packages/kaneme-com-packages.yml
  title: ''
  type: SDKs
  url: packages/kaneme-com-packages.yml
- group: build
  href: https://artifacts.apis.io/kaneme-com/packages/kaneme-com-packages.yml
  title: ''
  type: Packages
  url: packages/kaneme-com-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://kaneme.com/en/help
- group: company
  title: ''
  type: Blog
  url: https://kaneme.com/en/blog
- group: docs
  title: ''
  type: APIReference
  url: https://kaneme.com/en/developers/rest
- group: auth
  href: https://artifacts.apis.io/kaneme-com/security/kaneme-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/kaneme-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/kaneme-com/security/kaneme-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kaneme-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kaneme.com/
- group: docs
  title: ''
  type: Documentation
  url: https://kaneme.com/en/developers
- group: commercial
  title: ''
  type: Pricing
  url: https://kaneme.com/en/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kaneme.com/en/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kaneme.com/en/legal/privacy
created: '2026-11-13'
description: Kaneme provides AI-powered voice personalization, allowing users to create a unique synthetic voice that mimics their own writing style. The platform offers a free starter tier with 10 credits, no credit card required, and tools for developers to integrate voice generation via APIs. It emphasizes privacy, ensuring user data is not stored long‑term, and targets a broad range of applications from content creation to accessibility.
image: https://kaneme.com/opengraph-image?v=6
json_schemas:
- name: AuthorshipVerdict
  property_count: 22
  slug: kaneme-com-authorship-verdict
- name: CertificatePublished
  property_count: 9
  slug: kaneme-com-certificate-published
- name: CertifyResult
  property_count: 9
  slug: kaneme-com-certify-result
- name: GenerateResult
  property_count: 12
  slug: kaneme-com-generate-result
- name: PublicVerdict
  property_count: 14
  slug: kaneme-com-public-verdict
- name: Voice
  property_count: 14
  slug: kaneme-com-voice
jsonld:
- class_count: 47
  name: Kaneme Com Context
  property_count: 180
  slug: kaneme-com-context
layout: provider
modified: '2026-11-13'
name: Kaneme
nav: Providers
network: true
overview: 'Kaneme publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Certificat API, Compte API, Écriture API, and 5 more. Tagged areas include Company, Artificial Intelligence, Voice, and Personalization.


  The Kaneme catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Kaneme''s developer surface includes authentication, support, engineering blog, API reference, documentation, pricing, and 25 more developer resources.'
plans:
- name: Kaneme Plans Pricing
  plan_count: 4
  slug: kaneme-com-plans-pricing
random_paper: 29
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Kaneme API Rules
  rule_count: 54
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 7
  slug: kaneme-com-rules
score:
  band: developing
  composite: 52.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.06
      facet: regulatory
      mean: 15.1
      score: 28.8
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 47.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.65
  coverage:
    artifact_dirs: 25
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 68.4
    developer_ergonomics: 43.6
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 52.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
screenshot: https://apis.io/screenshots/kaneme-com/kaneme-com-2026-12-08T222415.png
security:
- kind: authentication
  name: Kaneme Authentication
  slug: kaneme-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Kaneme Domain Security
  slug: kaneme-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Kaneme Vulnerability Disclosure
  slug: kaneme-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: get-document
  slug: kaneme-com-get-document
  url: https://artifacts.apis.io/kaneme-com/skills/kaneme-com-get-document.md
slug: kaneme-com
tags:
- Company
- Artificial Intelligence
- Voice
- Personalization
website: https://kaneme.com/
---
