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
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/verifier-ma-facture-fr/llms/verifier-ma-facture-fr-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/verifier-ma-facture-fr-llms.txt
- group: other
  href: https://artifacts.apis.io/verifier-ma-facture-fr/hosts/verifier-ma-facture-fr-hosts.yml
  title: ''
  type: Hosts
  url: hosts/verifier-ma-facture-fr-hosts.yml
- group: other
  href: https://artifacts.apis.io/verifier-ma-facture-fr/vendors/verifier-ma-facture-fr-vendors.yml
  title: ''
  type: Vendors
  url: vendors/verifier-ma-facture-fr-vendors.yml
- group: auth
  href: https://artifacts.apis.io/verifier-ma-facture-fr/security/verifier-ma-facture-fr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/verifier-ma-facture-fr-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://verifier-ma-facture.fr/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://verifier-ma-facture.fr/
  reason: no-developer-program
  state: none
created: '2026-11-27'
description: Vérifier ma facture provides a free online tool to check the compliance of electronic invoices (Factur‑X) with the French 2026 reform. It analyses PDFs locally in the browser, evaluating 29 criteria such as PDF/A‑3 conformance, embedded XML structure, SIREN validation and tax details, without uploading any data to a server. The service targets French artisans and SMEs, offering a privacy‑preserving solution for mandatory electronic invoicing.
image: https://verifier-ma-facture.fr/og-image.png
layout: provider
modified: '2026-11-27'
name: Vérifier ma facture
nav: Providers
network: true
overview: Vérifier ma facture is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Invoicing, Factur-X, Compliance, and French.
random_paper: 3
score:
  band: minimal
  composite: 3.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 5.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.77
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 3.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Vérifier ma facture Domain Security
  slug: verifier-ma-facture-fr-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: verifier-ma-facture-fr
tags:
- Company
- Invoicing
- Factur-X
- Compliance
- French
website: https://verifier-ma-facture.fr/
---
