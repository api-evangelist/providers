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
    cli: quarter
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
  score: 1.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/paige/security/paige-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/paige-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.paige.ai/
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/paige_stock/
- group: company
  title: ''
  type: About
  url: https://www.paige.ai/about
- group: company
  title: ''
  type: Blog
  url: https://www.paige.ai/blog
- group: company
  title: ''
  type: News
  url: https://www.paige.ai/news
- group: operate
  title: ''
  type: PressReleases
  url: https://www.paige.ai/press-releases
- group: operate
  title: ''
  type: Support
  url: https://support.paige.ai/
- group: start
  title: ''
  type: SignUp
  url: https://www.paige.ai/request-a-trial
- group: start
  title: ''
  type: Login
  url: https://app.paige.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.paige.ai/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.paige.ai/privacy-policy-1
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Paige-AI
- group: auth
  title: ''
  type: Compliance
  url: https://www.paige.ai/ai-technology-and-services
- group: design
  href: https://artifacts.apis.io/paige/conformance/paige-conformance.yml
  title: ''
  type: Conformance
  url: conformance/paige-conformance.yml
- group: build
  href: https://artifacts.apis.io/paige/packages/paige-packages.yml
  title: ''
  type: Packages
  url: packages/paige-packages.yml
- group: build
  href: https://artifacts.apis.io/paige/packages/paige-packages.yml
  title: ''
  type: SDKs
  url: packages/paige-packages.yml
- group: build
  href: https://artifacts.apis.io/paige/cli/paige-cli.yml
  title: ''
  type: CLI
  url: cli/paige-cli.yml
- group: operate
  href: https://artifacts.apis.io/paige/changelog/paige-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/paige-changelog.yml
- group: agent
  href: https://artifacts.apis.io/paige/llms/paige-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/paige-llms.txt
- group: other
  href: https://artifacts.apis.io/paige/privacy/paige-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/paige-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/paige/compliance/paige-compliance.yml
  title: ''
  type: Attestations
  url: compliance/paige-compliance.yml
coverage:
  checked: '2026-08-04'
  detail: Paige markets "UnifAI" (an SDK plus APIs powering its AppLab marketplace) but ships that surface only to laboratory customers — its developer documentation host docs.paige.ai is CNAMEd to ReadMe.io yet returns Cloudflare error 1014 for every path, api.paige.ai/developer.paige.ai/unifai.paige.ai do not resolve at all, and the only public entry point is a "Request a trial" sales form.
  evidence:
  - status: 403
    url: https://docs.paige.ai/
  - status: 403
    url: https://docs.paige.ai/openapi.json
  - status: 404
    url: https://www.paige.ai/llms.txt
  - status: 404
    url: https://www.paige.ai/.well-known/security.txt
  - status: 200
    url: https://www.paige.ai/request-a-trial
  reason: customer-only-docs
  state: gated
created: '2026-08-04'
description: 'Paige (Paige AI, Inc.) is a New York City computational-pathology company founded in 2017 out of Memorial Sloan Kettering, and the first company to receive FDA authorization for a clinical AI application in digital pathology (Paige Prostate, De Novo 2021) alongside the FDA-cleared FullFocus whole-slide-image viewer. Its product line spans the Paige Platform, the Alba pathology copilot, OmniScreen, the AppLab third-party AI marketplace, and the openly published Virchow / Virchow2 / PRISM foundation-model family. Paige markets "UnifAI" — an SDK plus a set of APIs for vendor-neutral integration into laboratory workflows — but that developer surface is sold to laboratory customers rather than published: the developer docs host docs.paige.ai no longer resolves for the public. What Paige does publish openly is its research stack: the Paige-AI GitHub organization (paige-ml-sdk, philips-isyntax-rs, cdh1-cancer-res, omniscreen-eval-results) and the paige-ai Hugging Face organization
  carrying the Virchow and PRISM model weights. Paige was acquired by Tempus AI in September 2025.'
image: https://static1.squarespace.com/static/67cf140aa73e796561bb793f/t/67cf195030a3f94d4263b55d/1741625680290/Asset+1.png?format=1500w
layout: provider
modified: '2026-08-04'
name: Paige
nav: Providers
network: true
overview: 'Paige is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Machine Learning, Healthcare, and Health.


  Paige''s developer surface includes engineering blog, product news, support, signup flow, CLI, changelog, and 16 more developer resources.'
random_paper: 38
score:
  band: emerging
  composite: 22.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.35
      facet: regulatory
      mean: 12.1
      score: 14.4
      weight: 0.15
    base: 21.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.24
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 50.0
    operational_transparency: 19.0
  previous_composite: 22.2
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: tags
    regime: Health
    regime_id: health
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/paige/paige-2026-08-07T191306.png
security:
- kind: domain-security
  name: Paige Domain Security
  slug: paige-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: paige
tags:
- Company
- Artificial Intelligence
- Machine Learning
- Healthcare
- Health
- Digital Pathology
- Medical Imaging
- Oncology
- Diagnostics
- Life Sciences
- Foundation Models
- Medical Devices
website: https://www.paige.ai/
---
