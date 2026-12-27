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
  score: 3.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: auth
  title: ''
  type: Compliance
  url: https://www.vantel.com/security
- group: auth
  href: https://artifacts.apis.io/vantel/security/vantel-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/vantel-trust-center.yml
- group: design
  href: https://artifacts.apis.io/vantel/conformance/vantel-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vantel-conformance.yml
- group: other
  href: https://artifacts.apis.io/vantel/hosts/vantel-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/vantel-hosts.yml
- group: auth
  href: https://artifacts.apis.io/vantel/security/vantel-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vantel-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.vantel.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.vantel.com/legal/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.vantel.com/legal/terms
- group: company
  title: ''
  type: Newsroom
  url: https://www.vantel.com/news
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/vantel/
- group: other
  title: ''
  type: Subprocessors
  url: https://www.vantel.com/legal/dpa
- group: operate
  title: ''
  type: IncidentNotification
  url: https://www.vantel.com/legal/dpa
- group: other
  title: ''
  type: DataResidency
  url: https://www.vantel.com/security
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.vantel.com/legal/privacy-policy
coverage:
  checked: '2026-12-24'
  detail: Vantel's site (www.vantel.com, a Framer marketing site) links no docs, API reference or developer host, its security FAQ says the product is browser-only with "nothing to install or connect", and no OpenAPI, llms.txt, npm/PyPI package or GitHub org exists.
  evidence:
  - status: 200
    url: https://www.vantel.com/
  - status: 200
    url: https://www.vantel.com/security
  - status: 404
    url: https://www.vantel.com/llms.txt
  - status: 302
    url: https://app.vantel.com/
  - status: 404
    url: https://www.vantel.com/pricing
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: Vantel (Vantel AB, Stockholm) builds an AI placement platform for commercial insurance brokers placing mid-market and corporate programs. It drafts the request for quotation from the expiring policy, reviews coverage, compares carrier quotes against the requested cover with every answer cited to the exact clause, and provides client overview and portfolio intelligence. It is a browser-based SaaS with EU data residency (US residency available), SOC 2 Type II audited, and publishes no public API or developer program. Backed by Y Combinator.
image: https://framerusercontent.com/images/DPolau6oR9wRPkvjso5TrRjE.jpg
layout: provider
modified: '2026-12-24'
name: Vantel
nav: Providers
network: true
overview: Vantel is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Insurance, Insurtech, Commercial Insurance, and Insurance Brokers.
plans:
- name: Vantel Plans Pricing
  plan_count: 0
  slug: vantel-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 0
  name: Vantel Rate Limits
  slug: vantel-rate-limits
score:
  band: emerging
  composite: 15.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.05
      facet: regulatory
      mean: 16.6
      score: 30.3
      weight: 0.15
    base: 13.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.2
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: dora
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 30.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Vantel Domain Security
  slug: vantel-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Vantel Trust Center
  slug: vantel-trust-center
  summary_line: SOC 2 Type II
slug: vantel
tags:
- Company
- Insurance
- Insurtech
- Commercial Insurance
- Insurance Brokers
- Artificial Intelligence
- Document Processing
website: https://www.vantel.com/
---
