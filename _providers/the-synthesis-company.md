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
    rate_limit_signal: documented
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
- description: Early-access API for title/abstract and full-text screening of academic papers against inclusion criteria and structured data extraction from academic PDFs, returning validated, citation-linked data w
  name: The Synthesis Company Screening and Extraction API
  slug: screening-and-extraction-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/the-synthesis-company/plans/the-synthesis-company-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/the-synthesis-company-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.thesynthesis.company/
- group: auth
  href: https://artifacts.apis.io/the-synthesis-company/security/the-synthesis-company-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/the-synthesis-company-trust-center.yml
- group: agent
  href: https://artifacts.apis.io/the-synthesis-company/llms/the-synthesis-company-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/the-synthesis-company-llms.txt
- group: other
  href: https://artifacts.apis.io/the-synthesis-company/hosts/the-synthesis-company-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/the-synthesis-company-hosts.yml
- group: other
  href: https://artifacts.apis.io/the-synthesis-company/vendors/the-synthesis-company-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/the-synthesis-company-vendors.yml
- group: auth
  href: https://artifacts.apis.io/the-synthesis-company/security/the-synthesis-company-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/the-synthesis-company-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://thesynthesis.company
- group: docs
  title: ''
  type: Documentation
  url: https://www.thesynthesis.company/for/developers
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/synthesisco
- group: company
  title: ''
  type: Twitter
  url: https://x.com/SynthesisCoCA
- group: start
  title: ''
  type: SignUp
  url: https://synthesis-co.typeform.com/ai-labs
created: '2026-12-24'
description: The Synthesis Company (The Synthesis Company of California, Y Combinator 2024) builds Eva, a team of AI research agents for systematic literature reviews and living evidence synthesis. It screens titles, abstracts and full-text PDFs against inclusion criteria, extracts structured study data with citations to the exact PDF location, and verifies results with a multi-agent extractor/verifier/judge architecture and full audit trails. It serves pharma, CROs and academic researchers, and offers an early-access screening and extraction API for developers.
image: https://thesynthesis.company/opengraph-image.png
layout: provider
modified: '2026-12-24'
name: The Synthesis Company
nav: Providers
network: true
overview: 'The Synthesis Company is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Systematic Reviews, Evidence Synthesis, and Life Sciences.


  The Synthesis Company''s developer surface includes documentation, signup flow, and 10 more developer resources.'
plans:
- name: The Synthesis Company Plans Pricing
  plan_count: 2
  slug: the-synthesis-company-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 0
  name: The Synthesis Company Rate Limits
  slug: the-synthesis-company-rate-limits
score:
  band: emerging
  composite: 15.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.9
      facet: regulatory
      mean: 12.1
      score: 6.1
      weight: 0.15
    base: 16.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.47
  coverage:
    artifact_dirs: 9
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 64.3
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: The Synthesis Company Domain Security
  slug: the-synthesis-company-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: The Synthesis Company Trust Center
  slug: the-synthesis-company-trust-center
  summary_line: SOC 2 Type 2, HIPAA
slug: the-synthesis-company
tags:
- Company
- Artificial Intelligence
- Systematic Reviews
- Evidence Synthesis
- Life Sciences
- Research
- Data Extraction
- Agents
website: https://thesynthesis.company
---
