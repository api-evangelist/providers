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
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/precision-neuroscience/layer7-nbme2025/issues
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/precision-neuroscience/layer7-nbme2025/blob/main/LICENSE
- group: auth
  href: https://artifacts.apis.io/precision-neuroscience/security/precision-neuroscience-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/precision-neuroscience-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.precisionneuro.io/
- group: other
  title: ''
  type: Technology
  url: https://www.precisionneuro.io/our-technology
- group: company
  title: ''
  type: News
  url: https://www.precisionneuro.io/articles
- group: company
  title: ''
  type: Blog
  url: https://www.precisionneuro.io/articles/company-news
- group: other
  title: ''
  type: Research
  url: https://www.precisionneuro.io/articles/research
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/precision-neuroscience
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/precision-neuroscience/layer7-nbme2025
- group: agent
  href: https://artifacts.apis.io/precision-neuroscience/llms/precision-neuroscience-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/precision-neuroscience-llms.txt
- group: design
  href: https://artifacts.apis.io/precision-neuroscience/conformance/precision-neuroscience-conformance.yml
  title: ''
  type: Conformance
  url: conformance/precision-neuroscience-conformance.yml
- group: company
  title: ''
  type: Careers
  url: https://www.precisionneuro.io/careers
- group: operate
  title: ''
  type: Contact
  url: https://www.precisionneuro.io/contact
- group: company
  title: ''
  type: Partners
  url: https://www.precisionneuro.io/partner-with-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.precisionneuro.io/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.precisionneuro.io/privacy-policy
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/precision-neuroscience_stock/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/precision-neuroscience-corporation
- group: commercial
  href: https://artifacts.apis.io/precision-neuroscience/terms/precision-neuroscience-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/precision-neuroscience-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/precision-neuroscience/privacy/precision-neuroscience-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/precision-neuroscience-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/precision-neuroscience/eligibility/precision-neuroscience-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/precision-neuroscience-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/precision-neuroscience/ai-preferences/precision-neuroscience-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/precision-neuroscience-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/precision-neuroscience/data-license/precision-neuroscience-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/precision-neuroscience-data-license.yml
coverage:
  checked: '2026-08-05'
  detail: 'Precision Neuroscience ships an FDA-cleared implantable medical device and runs no developer program — every /.well-known/ path, /llms.txt, /openapi.json and /graphql returns a Next.js 404 on www.precisionneuro.io, no api./developer./portal./status. host resolves, the only docs host that does resolve (docs.precisionneuro.io) is a PRIVATE GitHub Pages site that 302s to github.com/pages/auth, and the company''s verified GitHub org holds exactly one public repo: an Apache-2.0 research notebook.'
  evidence:
  - status: 404
    url: https://www.precisionneuro.io/openapi.json
  - status: 404
    url: https://www.precisionneuro.io/llms.txt
  - status: 404
    url: https://www.precisionneuro.io/.well-known/agent-card.json
  - status: 302
    url: https://docs.precisionneuro.io/
  - status: 200
    url: https://api.github.com/orgs/precision-neuroscience/repos
  reason: no-developer-program
  state: none
created: '2026-08-05'
description: 'Precision Neuroscience is a New York City brain-computer interface company founded in 2021 by Benjamin Rapoport, Michael Mager, Demetrios Papageorgiou and Mark Hettick, with additional sites in Santa Clara, California and Addison, Texas. Its product is the Layer 7 Cortical Interface, a thin-film microelectrode array that lies on the surface of the cortex rather than penetrating brain tissue, and is designed to be removable and upgradable. The array received FDA 510(k) clearance for recording, monitoring and stimulating on the brain surface for implantation durations of up to 30 days, and the company reports 95+ clinical study participants across 15+ hospital partnerships — Mount Sinai, Penn Medicine, Johns Hopkins, Mass General Brigham, Northwestern, Emory, Barrow Neurological Institute and others — plus a strategic partnership with Medtronic. Precision sells a regulated medical device, not software services. It runs no developer program: no public API, SDK, webhooks, developer
  portal or machine-readable specification is published anywhere on its domain. Its only public engineering surface is a verified GitHub organization whose single public repository is an Apache-2.0 research notebook accompanying a 2025 neural-decoding result.'
image: https://cdn.sanity.io/images/883wn8od/production/27b30ec3135c38d300a7ad288ad4d71b142bdcd1-1200x630.png?fm=webp&w=1200&q=75
layout: provider
modified: '2026-08-05'
name: Precision Neuroscience
nav: Providers
network: true
overview: 'Precision Neuroscience is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Brain-Computer Interface, Neurotechnology, Medical Devices, and Neuroscience.


  Precision Neuroscience''s developer surface includes product news, engineering blog, and 22 more developer resources.'
random_paper: 20
score:
  band: emerging
  composite: 12.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 12.1
      score: 12.4
      weight: 0.15
    - against: base
      contribution: -1.37
      facet: open_source
      score: 0.0
      weight: 0.1
    base: 13.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.39
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 4.8
  open_source:
    applies: true
    score: 0.0
  previous_composite: 12.4
  provenance:
    conformance: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/precision-neuroscience/precision-neuroscience-2026-09-02T151910.png
security:
- kind: domain-security
  name: Precision Neuroscience Domain Security
  slug: precision-neuroscience-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: precision-neuroscience
tags:
- Company
- Brain-Computer Interface
- Neurotechnology
- Medical Devices
- Neuroscience
- Implantable Devices
- Neural Interfaces
- Health Tech
- Clinical Research
- Deep Tech
website: https://www.precisionneuro.io/
---
