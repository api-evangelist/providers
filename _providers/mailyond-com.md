---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
api_count: 1
apis:
- description: API for sending and receiving email across domains. Documentation page at https://mailyond.com/agents
  name: Mailyond API
  slug: mailyond-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/mailyond-com/plans/mailyond-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mailyond-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/mailyond-com/conformance/mailyond-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mailyond-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mailyond-com/llms/mailyond-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mailyond-com-llms.txt
- group: other
  href: https://artifacts.apis.io/mailyond-com/hosts/mailyond-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mailyond-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/mailyond-com/vendors/mailyond-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mailyond-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mailyond.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mailyond.com/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://mailyond.com/login
- group: company
  title: ''
  type: Blog
  url: https://mailyond.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://mailyond.com/blog/cloudflare-email-forwarding
- group: auth
  href: https://artifacts.apis.io/mailyond-com/security/mailyond-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mailyond-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mailyond.com/
coverage:
  checked: '2026-11-17'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL spec found on the provider's hosts.
  evidence:
  - status: error
    url: https://api.mailyond.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-17'
description: Mailyond is a multi‑domain email management platform operated by CraftCodely SRL. It lets users send and receive email across all their owned domains via a unified inbox and a Resend‑compatible API. Features include DNS‑based domain setup, API‑driven transactional email sending, and AI‑assisted inbox handling through agents like Claude and Grok Bot. Pricing starts at $10/month for up to five domains, with unlimited addresses and 5,000 emails per month.
image: https://mailyond.com/images/preview-3.png
layout: provider
modified: '2026-11-17'
name: Mailyond
nav: Providers
network: true
overview: 'Mailyond is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Email, Software-as-a-Service, Multi-Domain, and Resend-compatible.


  Mailyond''s developer surface includes engineering blog, getting-started guide, and 10 more developer resources.'
plans:
- name: Mailyond Plans Pricing
  plan_count: 3
  slug: mailyond-com-plans-pricing
random_paper: 25
score:
  band: emerging
  composite: 21.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 21.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.04
  coverage:
    artifact_dirs: 14
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 21.0
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mailyond-com/mailyond-com-2026-12-08T225822.png
security:
- kind: domain-security
  name: Mailyond Domain Security
  slug: mailyond-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: mailyond-com
tags:
- Email
- Software-as-a-Service
- Multi-Domain
- Resend-compatible
website: https://mailyond.com/
---
