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
  title: ''
  type: Compliance
  url: https://docuten.com/en/security-policy/
- group: other
  href: https://artifacts.apis.io/docuten/hosts/docuten-hosts.yml
  title: ''
  type: Hosts
  url: hosts/docuten-hosts.yml
- group: other
  href: https://artifacts.apis.io/docuten/vendors/docuten-vendors.yml
  title: ''
  type: Vendors
  url: vendors/docuten-vendors.yml
- group: docs
  title: ''
  type: APIReference
  url: https://developers.docuten.com/es/
- group: auth
  href: https://artifacts.apis.io/docuten/security/docuten-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/docuten-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/docuten/security/docuten-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/docuten-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://docuten.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docuten.com/es/apis-e-integracion/documentacion-de-apis/
- group: company
  title: ''
  type: Blog
  url: https://docuten.com/es/blog/
- group: operate
  title: ''
  type: Support
  url: https://docuten.com/es/contacto/
- group: other
  href: https://artifacts.apis.io/docuten/compliance/docuten-compliance.yml
  title: ''
  type: Attestations
  url: compliance/docuten-compliance.yml
created: '2026-10-20'
description: Docuten provides digital compliance solutions for electronic invoicing, document signing, and regulatory filing across multiple sectors such as food, logistics, construction, and education. Their platform enables businesses to automate electronic invoices, receive invoices, digitally sign internal and commercial documents, and manage transport documentation like DeCA and eCMR, ensuring legal validity and streamlined processes. Docuten also offers integrations with ERP systems and APIs for developers to embed these capabilities into their own applications.
image: https://docuten.com/wp-content/uploads/2026/07/oficina-docuten.jpg
layout: provider
modified: '2026-10-20'
name: Docuten
nav: Providers
network: true
overview: 'Docuten is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Invoicing, E-Signature, Compliance, and Spain.


  Docuten''s developer surface includes API reference, documentation, engineering blog, support, and 7 more developer resources.'
random_paper: 34
score:
  band: minimal
  composite: 10.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.07
      facet: regulatory
      mean: 15.1
      score: 8.0
      weight: 0.15
    base: 11.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.93
  coverage:
    artifact_dirs: 10
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 39.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - spain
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
  previous_composite: 10.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/docuten/docuten-2026-11-03T130905.png
security:
- kind: domain-security
  name: Docuten Domain Security
  slug: docuten-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Docuten Trust Center
  slug: docuten-trust-center
  summary_line: ISO 27001, GDPR
slug: docuten
tags:
- Invoicing
- E-Signature
- Compliance
- Spain
website: https://docuten.com/
---
