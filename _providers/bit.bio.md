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
  type: BlogRSS
  url: https://www.bit.bio/blog/rss.xml
- group: auth
  href: https://artifacts.apis.io/bit.bio/security/bit.bio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bit.bio-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/bit.bio/llms/bit.bio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bit.bio-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.bit.bio/
- group: other
  title: ''
  type: Products
  url: https://www.bit.bio/products
- group: other
  title: ''
  type: Platform
  url: https://www.bit.bio/platform
- group: operate
  title: ''
  type: Support
  url: https://www.bit.bio/support/technical-support
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.bit.bio/support/technical-faqs
- group: company
  title: ''
  type: Blog
  url: https://www.bit.bio/blog
- group: company
  title: ''
  type: News
  url: https://www.bit.bio/news
- group: operate
  title: ''
  type: ContactUs
  url: https://www.bit.bio/contact-us
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Bit-Bio
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bit.bio/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bit.bio/hubfs/Documents/Standard-Terms-and-Conditions-for-Sale-of-Goods-and-Services_v04.pdf
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/bitbioltd/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/bitbio
- group: other
  title: ''
  type: SecondaryMarket
  url: https://www.hiive.com/securities/bit.bio-stock
- group: commercial
  href: https://artifacts.apis.io/bit.bio/terms/bit.bio-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bit.bio-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bit.bio/privacy/bit.bio-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bit.bio-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bit.bio/eligibility/bit.bio-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bit.bio-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/bit.bio/data-license/bit.bio-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bit.bio-data-license.yml
coverage:
  checked: '2026-08-07'
  detail: bit.bio sells cryopreserved human iPSC-derived cell vials and CRISPR screening services, ordered through a HubSpot marketing site and a Shopify storefront; there is no developer subdomain, no spec at any host root, and the only machine-readable endpoints on shop.bit.bio are Shopify platform defaults that an unrelated Shopify store returns identically.
  evidence:
  - status: 404
    url: https://www.bit.bio/openapi.json
  - status: 404
    url: https://www.bit.bio/.well-known/api-catalog
  - status: 404
    url: https://www.bit.bio/.well-known/agent-card.json
  - status: 404
    url: https://www.bit.bio/llms.txt
  - status: 404
    url: https://bitbiodiscovery.com/openapi.json
  - status: 200
    url: https://shop.bit.bio/.well-known/openid-configuration
  - status: 200
    url: https://www.allbirds.com/.well-known/openid-configuration
  reason: not-a-software-company
  state: none
created: '2026-08-07'
description: bit.bio is a Cambridge, UK synthetic biology company founded in 2016 by stem cell biologist and neurosurgeon Mark Kotter, headquartered at the Babraham Research Campus with a second site in San Francisco and a discovery subsidiary (bit.bio discovery GmbH) in Vienna. Its proprietary opti-ox cell coding technology uses a dual genomic safe harbour approach to deterministically reprogram human induced pluripotent stem cells (iPSCs) into defined, consistent human cell types at industrial scale. The company sells these as ioCells — ioWild Type Cells, ioDisease Model Cells and CRISPR-Ready ioCells covering neurons, microglia, hepatocytes, glial and muscle lineages — plus custom iPSC-derived cell development and expert-led CRISPR functional genomics screening services for research, drug discovery and cell therapy. Products are sold as physical cell vials through a web storefront and a distributor network; bit.bio publishes no developer program, public API, or machine-readable API contract.
image: https://14527135.fs1.hubspotusercontent-na1.net/hubfs/14527135/Logos/bit.bio/bitbio-logotype-no_tagline-color-positive-RGB.png
layout: provider
modified: '2026-10-06'
name: Bit.bio
nav: Providers
network: true
overview: 'Bit.bio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Synthetic Biology, Biotechnology, Life Sciences, and Stem Cells.


  Bit.bio''s developer surface includes support, engineering blog, product news, and 18 more developer resources.'
random_paper: 39
score:
  band: emerging
  composite: 12.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 12.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.47
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 50.0
    operational_transparency: 4.8
  previous_composite: 12.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bit.bio/bit.bio-2026-08-07T162518.png
security:
- kind: domain-security
  name: Bit.bio Domain Security
  slug: bit.bio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bit.bio
tags:
- Company
- Synthetic Biology
- Biotechnology
- Life Sciences
- Stem Cells
- Cell Therapy
- Drug Discovery
- Genomics
- CRISPR
- Research Reagents
website: https://www.bit.bio/
---
