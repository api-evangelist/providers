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
api_count: 1
apis:
- description: Alexi does not publish a public developer API; the platform is a private SaaS service with no publicly documented endpoints.
  name: Alexi API
  slug: alexi-api
artifact_total: 3
common:
- group: company
  title: ''
  type: Newsroom
  url: https://www.alexi.com/press
- group: auth
  title: ''
  type: Compliance
  url: https://www.alexi.com/security
- group: agent
  href: https://artifacts.apis.io/alexi/llms/alexi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/alexi-llms.txt
- group: other
  href: https://artifacts.apis.io/alexi/hosts/alexi-hosts.yml
  title: ''
  type: Hosts
  url: hosts/alexi-hosts.yml
- group: other
  href: https://artifacts.apis.io/alexi/vendors/alexi-vendors.yml
  title: ''
  type: Vendors
  url: vendors/alexi-vendors.yml
- group: auth
  href: https://artifacts.apis.io/alexi/security/alexi-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/alexi-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/alexi/security/alexi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/alexi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.alexi.com
- group: other
  title: ''
  type: PrivateEnvironment
  url: https://www.alexi.com/ai-engine/private-environment
- group: build
  title: ''
  type: Integrations
  url: https://www.alexi.com/ai-engine/integrations
- group: other
  title: ''
  type: DeploymentOptions
  url: https://www.alexi.com/ai-engine/deployment-options
- group: other
  title: ''
  type: Litigation
  url: https://www.alexi.com/solutions/litigation
- group: other
  title: ''
  type: CustomerStories
  url: https://www.alexi.com/customer-stories
- group: other
  title: ''
  type: Resources
  url: https://www.alexi.com/resources
- group: company
  title: ''
  type: Blog
  url: https://www.alexi.com/alexi-blog
- group: operate
  title: ''
  type: FAQ
  url: https://www.alexi.com/faqs
- group: company
  title: ''
  type: About
  url: https://www.alexi.com/about
- group: auth
  title: ''
  type: Security
  url: https://www.alexi.com/security
- group: operate
  title: ''
  type: Contact
  url: https://www.alexi.com/contact
- group: other
  title: ''
  type: BookConsultation
  url: https://www.alexi.com/book-a-consultation
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.alexi.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.alexi.com/terms-of-service
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/alexi_legal_ai
- group: commercial
  href: https://artifacts.apis.io/alexi/terms/alexi-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/alexi-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/alexi/privacy/alexi-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/alexi-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/alexi/compliance/alexi-compliance.yml
  title: ''
  type: Attestations
  url: compliance/alexi-compliance.yml
- group: other
  href: https://artifacts.apis.io/alexi/eligibility/alexi-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/alexi-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/alexi/ai-preferences/alexi-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/alexi-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/alexi/data-license/alexi-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/alexi-data-license.yml
coverage:
  checked: '2026-12-07'
  detail: No machine‑readable API specification was found; the only OpenAPI file discovered was a sample from a unrelated GitHub repo and its server points to sandbox.mintlify.com, not Alexi.
  evidence:
  - status: 200
    url: https://raw.githubusercontent.com/alexi/docs/main/api-reference/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-05-24'
description: Alexi is a Toronto, Ontario, Canada based legal artificial intelligence company that operates a private AI platform purpose-built for law firms, unifying legal research, drafting, and analysis into a single, single-tenant environment. Founded in 2017 by Mark Doble and a team of lawyers and technologists, Alexi specializes in litigation workflows — generating research memos grounded in primary law, identifying controlling authority and jurisdiction-specific requirements, framing case strategy, and producing persuasive first drafts that reflect a firm's voice, citation style, and approved structures. The platform also supports transactional work, document review and comparison, knowledge management, and firm-specific playbook application. Alexi's architecture combines a retrieval-first approach grounded in cited authority with agentic reasoning, delivered through a private cloud deployment so that firms retain ownership and sovereignty over their data, models, and workflows. Coverage
  spans all 50 U.S. states, Washington D.C., federal law, and all Canadian provinces and territories (excluding Quebec). The platform integrates with 20+ tools including iManage, NetDocuments, SharePoint, Elite 3E, Aderant, Litify, Actionstep, Filevine, Microsoft Word, Excel, Teams, Outlook, Zoom, DocuSign, Adobe Sign, Azure, AWS, Datasite, Intralinks, and Firmex. Alexi is SOC 2 certified, employs AES-256 encryption, and reports 99% uptime with customer firms including Dentons, Robins Appleby, Gluckstein Lawyers, MacLean Law, and Mongillo Law. The company's revenue model is SaaS subscription (Alexi Core and Alexi Advanced tiers); there is no public developer API, SDK, or open-source release, and integrations are delivered as turnkey enterprise connectors rather than a publicly documented integration platform.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/alexi.png
layout: provider
modified: '2026-05-24'
name: Alexi
nav: Providers
network: true
overview: 'Alexi is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Legal, Legal Tech, Legal AI, Litigation, and Legal Research.


  Alexi''s developer surface includes engineering blog, FAQ, and 27 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 19.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 18.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.96
  coverage:
    artifact_dirs: 18
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 66.1
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 19.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/alexi/alexi-2026-06-20T171519.png
security:
- kind: domain-security
  name: Alexi Domain Security
  slug: alexi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Alexi Trust Center
  slug: alexi-trust-center
  summary_line: SOC 2
slug: alexi
tags:
- Legal
- Legal Tech
- Legal AI
- Litigation
- Legal Research
- Brief Drafting
- Law Firms
- Document Drafting
- RAG
- AI Agents
- Private AI
- Single Tenant
- Knowledge Management
- Canada
- Toronto
website: https://www.alexi.com
---
