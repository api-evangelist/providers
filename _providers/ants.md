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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/ants/llms/ants-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ants-llms.txt
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.data.gouv.fr/pages/legal/legal-notice
- group: start
  title: ''
  type: SignUp
  url: https://www.data.gouv.fr/register?next=/dataservices
- group: docs
  title: ''
  type: APIReference
  url: https://www.data.gouv.fr/pages/spd/reference
- group: docs
  title: ''
  type: Documentation
  url: https://doc.transport.data.gouv.fr/
- group: auth
  href: https://artifacts.apis.io/ants/security/ants-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/ants-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/ants/well-known/ants-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ants-well-known.yml
- group: other
  href: https://artifacts.apis.io/ants/hosts/ants-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ants-hosts.yml
- group: auth
  href: https://artifacts.apis.io/ants/security/ants-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ants-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ants/security/ants-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ants-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ants.gouv.fr/
- group: operate
  title: ''
  type: Support
  url: https://ants.gouv.fr/contactez-nous
- group: company
  title: ''
  type: LinkedIn
  url: https://fr.linkedin.com/company/france-titres
coverage:
  checked: '2026-11-24'
  detail: ANTS's only machine interface, the town-hall appointment interoperability API for scheduling editors, has technical documentation supplied by the ants-rdvmairie project team only after a convention with ANTS is signed; ants.gouv.fr publishes no API docs or contract.
  evidence:
  - status: 200
    url: https://rendezvouspasseport.ants.gouv.fr/rejoindre-la-demarche
  - status: 200
    url: https://ants.gouv.fr/
  reason: customer-only-docs
  state: gated
created: '2026-11-24'
description: 'France Titres, the Agence Nationale des Titres Sécurisés (ANTS), is the French State agency under the Ministry of the Interior that issues secure documents: vehicle registration certificates, driving licences, passports and national identity cards, through online services such as immatriculation.ants.gouv.fr, permisdeconduire.ants.gouv.fr and passeport.ants.gouv.fr. It operates the national town-hall appointment search engine (rendezvouspasseport.ants.gouv.fr), to which scheduling software editors connect through an interoperability interface whose technical documentation is only supplied by the project team after a convention is signed. ANTS publishes no public API, OpenAPI or developer portal of its own; its vehicle registration data is exposed to administrations through API Particulier, which is operated by DINUM rather than ANTS.'
layout: provider
modified: '2026-11-24'
name: France Titres (ANTS)
nav: Providers
network: true
overview: 'France Titres (ANTS) is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Government, France, Identity documents, and Vehicle Registration.


  France Titres (ANTS)''s developer surface includes signup flow, API reference, documentation, support, and 9 more developer resources.'
random_paper: 38
score:
  band: emerging
  composite: 14.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.72
      facet: regulatory
      mean: 13.3
      score: 18.1
      weight: 0.15
    base: 13.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.22
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 51.8
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ants/ants-2026-12-08T192335.png
security:
- kind: domain-security
  name: France Titres (ANTS) Domain Security
  slug: ants-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: France Titres (ANTS) Vulnerability Disclosure
  slug: ants-vulnerability-disclosure
  summary_line: no policy recorded
slug: ants
tags:
- Company
- Government
- France
- Identity documents
- Vehicle Registration
- Public Sector
website: https://ants.gouv.fr/
---
