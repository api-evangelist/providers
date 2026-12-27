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
- group: company
  title: ''
  type: Website
  url: https://www.atombeamtech.com/
- group: company
  title: ''
  type: Blog
  url: https://www.atombeamtech.com/blog
- group: operate
  title: ''
  type: Support
  url: https://customersupport.atombeamtech.com/
- group: start
  title: ''
  type: Login
  url: https://acp.atombeamtech.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.atombeamtech.com/utility/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.atombeamtech.com/utility/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AtomBeam
- group: agent
  href: https://artifacts.apis.io/atombeam/llms/atombeam-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/atombeam-llms.txt
- group: auth
  href: https://artifacts.apis.io/atombeam/security/atombeam-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/atombeam-domain-security.yml
- group: operate
  title: ''
  type: FAQ
  url: https://www.atombeamtech.com/faq
- group: start
  title: ''
  type: Demo
  url: https://www.atombeamtech.com/demo
- group: other
  title: ''
  type: Products
  url: https://www.atombeamtech.com/products/overview
- group: company
  title: ''
  type: Partners
  url: https://www.atombeamtech.com/partners/partners
- group: company
  title: ''
  type: Newsroom
  url: https://www.atombeamtech.com/about/newsroom
- group: company
  title: ''
  type: InvestorRelations
  url: https://www.atombeamtech.com/investor-hub
- group: other
  title: ''
  type: Crowdfunding
  url: https://www.startengine.com/offering/atombeam
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/atombeam_stock/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/atombeam
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UCVR_l_tlXbNgEsUwSlKSgRg
- group: commercial
  href: https://artifacts.apis.io/atombeam/terms/atombeam-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/atombeam-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/atombeam/privacy/atombeam-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/atombeam-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/atombeam/eligibility/atombeam-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/atombeam-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/atombeam/ai-preferences/atombeam-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/atombeam-ai-preferences.yml
coverage:
  checked: '2026-08-06'
  detail: AtomBeam runs a real production API — acg-api.atombeamtech.com, the AWS API Gateway backend of its "Codebook Generator" customer portal, whose Angular bundle names the codebooks/, datasets/, companies/, simulation/, reports/, users/, categories/, notifications/ and tracking/ collections — but it answers 403 Forbidden on every path including /openapi.json, and the guides that would document it live inside a Jira Service Management portal that 302s to a login; the only public technical collateral is a set of Neurpac datasheet PDFs behind email-capture download forms.
  evidence:
  - status: 403
    url: https://acg-api.atombeamtech.com/openapi.json
  - status: 403
    url: https://acg-api.atombeamtech.com/
  - status: 302
    url: https://customersupport.atombeamtech.com/
  - status: 200
    url: https://www.atombeamtech.com/llms.txt
  - status: 404
    url: https://www.atombeamtech.com/.well-known/agent-card.json
  reason: customer-only-docs
  state: gated
created: '2026-08-06'
description: 'AtomBeam Technologies is a Moraga, California software company founded in 2017 that sells "Compaction" — a machine-learning approach to shrinking machine-generated data that replaces recurring bit-level patterns with codewords drawn from a trained codebook, rather than compressing bytes. Its Neurpac product is an on-premises, protocol-agnostic bidirectional compaction tunnel that reduces IoT, telemetry and file payloads by roughly 75% while encrypting and obfuscating them in transit; Neurcom and PCM are earlier-stage research products. AtomBeam licenses the software to IoT device and gateway makers, satellite and LPWAN operators, telcos, and the US Department of Defense, and has raised capital through Regulation A and Regulation CF crowdfunding on StartEngine. There is no public developer API program: the customer-facing surface is the login-gated AtomBeam Customer Portal (codebook generation and simulation) plus a Jira Service Management support portal.'
image: https://cdn.prod.website-files.com/65ee960bca00890dd416e95c/65f8f36d0922a632a016240d_logo.png
layout: provider
modified: '2026-08-06'
name: AtomBeam
nav: Providers
network: true
overview: 'AtomBeam is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Data Compression, IoT, Edge Computing, and Satellite Communications.


  AtomBeam''s developer surface includes engineering blog, support, FAQ, YouTube channel, and 19 more developer resources.'
random_paper: 38
score:
  band: emerging
  composite: 15.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.61
      facet: regulatory
      mean: 15.1
      score: 11.0
      weight: 0.15
    base: 15.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.2
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 57.1
    operational_transparency: 4.8
  previous_composite: 15.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/atombeam/atombeam-2026-08-07T161858.png
security:
- kind: domain-security
  name: AtomBeam Domain Security
  slug: atombeam-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: atombeam
tags:
- Company
- Data Compression
- IoT
- Edge Computing
- Satellite Communications
- Machine Learning
- Data Management
- Defense
- Telemetry
website: https://www.atombeamtech.com/
---
