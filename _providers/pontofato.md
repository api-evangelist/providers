---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: flavored
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 63.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 29
  human_in_the_loop: 3
  name: PontoFato Agentic Access
  operation_count: 85
  slug: pontofato-agentic-access
  summary_line: 85 operations · 29 acting · 3 human-in-the-loop
api_count: 2
apis:
- baseURL: https://pontofato.com
  baseurl_source: spec
  conformant_ops: 0
  description: The Apis.json API from PontoFato — 1 operation(s) for apis.json.
  name: PontoFato Apis.json API
  phrasing_intents:
  - id: get_apis_json
    intent: Get the APIs.json index
    question: Where is the APIs.json index that APIs.io harvests?
  phrasing_ops: 1
  slug: pontofato-apis-json-api
- baseURL: https://pontofato.com
  baseurl_source: spec
  conformant_ops: 0
  description: The Buscar API from PontoFato — 1 operation(s) for buscar.
  name: PontoFato Buscar API
  phrasing_intents:
  - id: buscar
    intent: Search addresses by text
    question: How do I find an address by name in a city and state?
  phrasing_ops: 1
  slug: pontofato-buscar-api
- baseURL: https://pontofato.com
  baseurl_source: spec
  description: The Cep API from PontoFato — 2 operation(s) for cep.
  name: PontoFato Cep API
  phrasing_intents:
  - id: cep
    intent: Look up a CEP's CNEFE points
    question: Which CNEFE points exist for a Brazilian postal code?
  - id: unidades
    intent: List the units of a CEP
    question: Which apartments or stores are registered at a CEP?
  phrasing_ops: 2
  slug: pontofato-cep-api
- baseURL: https://pontofato.com
  baseurl_source: spec
  description: The Contact API from PontoFato — 1 operation(s) for contact.
  name: PontoFato Contact API
  phrasing_intents:
  - id: contact
    intent: Contact support with a message
    question: Can I send a support message to Pontofato through the API?
  phrasing_ops: 1
  slug: pontofato-contact-api
- baseURL: https://pontofato.com
  baseurl_source: spec
  description: The Credito API from PontoFato — 1 operation(s) for credito.
  name: PontoFato Credito API
  phrasing_intents:
  - id: post_api_credito
    intent: Buy prepaid credit with US dollars
    question: How do I buy prepaid credit for a set amount of US dollars?
  - id: get_api_credito
    intent: Check credit balance and recent movements
    question: How much credit do I have left and what has moved recently?
  - id: get_api_credito_x402_saude
    intent: Check the x402 verifier health
    question: Is the x402 verifier working and how many tasks does it have?
  - id: get_api_credito_barrados_saude
    intent: List people blocked on this site in the last 24 hours
    question: Who paid and got blocked on this site in the last 24 hours?
  - id: get_api_credito_conta
    intent: Get the session account's credit balance
    question: What is the balance of the account I am signed in to?
  - id: post_api_credito_conta
    intent: Link prepaid credit to my session account
    question: How do I link credit I bought without an account to my signed-in account?
  - id: get_api_credito_indicacao
    intent: Get my referral link and progress
    question: What is my referral link and how many friends have I invited?
  - id: post_api_credito_indicacao
    intent: Record a referral sign-up
    question: How do I record that someone joined through my referral link?
  phrasing_ops: 15
  slug: pontofato-credito-api
- baseURL: https://pontofato.com
  baseurl_source: spec
  conformant_ops: 1
  description: The Empresas API from PontoFato — 1 operation(s) for empresas.
  name: PontoFato Empresas API
  phrasing_intents:
  - id: empresas
    intent: Find CNPJs in a postal code
    question: Which CNPJs are registered in a postal code?
  phrasing_ops: 1
  slug: pontofato-empresas-api
- baseURL: https://pontofato.com
  baseurl_source: spec
  conformant_ops: 1
  description: The Health API from PontoFato — 1 operation(s) for health.
  name: PontoFato Health API
  phrasing_intents:
  - id: health
    intent: Check database and coverage health
    question: Is the database up and which states does it cover?
  phrasing_ops: 1
  slug: pontofato-health-api
- baseURL: https://pontofato.com
  baseurl_source: spec
  conformant_ops: 1
  description: The Local API from PontoFato — 1 operation(s) for local.
  name: PontoFato Local API
  phrasing_intents:
  - id: get_api_local
    intent: Get my city and state from Cloudflare
    question: Which city and state is my request coming from, per Cloudflare?
  phrasing_ops: 1
  slug: pontofato-local-api
- baseURL: https://pontofato.com
  baseurl_source: spec
  description: The Mcp API from PontoFato — 1 operation(s) for mcp.
  name: PontoFato MCP API
  phrasing_intents:
  - id: post_mcp
    intent: Connect to the MCP server
    question: How do I connect to the MCP server and list its tools?
  phrasing_ops: 1
  slug: pontofato-mcp-api
- baseURL: https://pontofato.com
  baseurl_source: spec
  conformant_ops: 1
  description: The Metrics API from PontoFato — 1 operation(s) for metrics.
  name: PontoFato Metrics API
  phrasing_intents:
  - id: get_api_metrics
    intent: Get the operator dashboard metrics
    question: How much has the API been used over the last seven days?
  phrasing_ops: 1
  slug: pontofato-metrics-api
- baseURL: https://pontofato.com
  baseurl_source: spec
  description: The Okf API from PontoFato — 1 operation(s) for okf.
  name: PontoFato Okf API
  phrasing_intents:
  - id: get_okf_by_arquivo
    intent: Get an Open Knowledge Format bundle
    question: How do I get the Open Knowledge Format bundle for a record?
  - id: get_okf_by_tipo_by_id_md
    intent: Get an Open Knowledge Format record as markdown
    question: Can I get a CEP record as OKF markdown?
  phrasing_ops: 2
  slug: pontofato-okf-api
- baseURL: https://pontofato.com
  baseurl_source: spec
  conformant_ops: 1
  description: The PontoFato API from PontoFato — 1 operation(s) for pontofato.
  name: PontoFato Ponto Fato API
  phrasing_intents:
  - id: api_index
    intent: List the API index and MCP tools
    question: What does the Ponto Fato API index describe?
  phrasing_ops: 1
  slug: pontofato-pontofato-api
- baseURL: https://pontofato.com
  baseurl_source: spec
  conformant_ops: 1
  description: The Proximo API from PontoFato — 1 operation(s) for proximo.
  name: PontoFato Proximo API
  phrasing_intents:
  - id: proximo
    intent: Find the nearest CNEFE point
    question: Which CNEFE point is closest to a given latitude and longitude?
  phrasing_ops: 1
  slug: pontofato-proximo-api
- baseURL: https://pontofato.com
  baseurl_source: spec
  description: The Raio API from PontoFato — 1 operation(s) for raio.
  name: PontoFato Raio API
  phrasing_intents:
  - id: raio
    intent: Find CEPs within a radius of a point
    question: Which CEPs are within 2000 meters of a given address?
  phrasing_ops: 1
  slug: pontofato-raio-api
- baseURL: https://pontofato.com
  baseurl_source: spec
  description: The Vizinhanca API from PontoFato — 1 operation(s) for vizinhanca.
  name: PontoFato Vizinhanca API
  phrasing_intents:
  - id: vizinhanca
    intent: Find businesses near a location
    question: Which active businesses are near a given CEP?
  phrasing_ops: 1
  slug: pontofato-vizinhanca-api
- baseURL: https://pontofato.com
  baseurl_source: spec
  description: The .well Known API from PontoFato — 1 operation(s) for .well known.
  name: PontoFato .well Known API
  phrasing_intents:
  - id: get_well_known_by_arquivo
    intent: Read the well-known discovery file
    question: How do I read the well-known discovery document for a file?
  phrasing_ops: 1
  slug: pontofato-well-known-api
- baseURL: https://pontofato.com
  baseurl_source: declared
  description: The Account API from PontoFato — 10 operation(s) for account.
  name: PontoFato Account API
  phrasing_intents:
  - id: get_api_account_profile
    intent: Read my account profile
    question: What name, locale and time zone does my account use?
  - id: get_api_account_avatar
    intent: Get my account profile photo
    question: Can I download my profile picture?
  - id: get_api_account_keys
    intent: List my API keys
    question: Which API keys do I have?
  - id: post_api_account_keys_create
    intent: Create an API key
    question: How do I generate an API key for a script?
  - id: post_api_account_keys_revoke
    intent: Revoke an API key
    question: How do I stop an API key from working?
  - id: get_api_account_apps
    intent: List connected apps
    question: Which apps have access to my account?
  - id: post_api_account_apps_revoke
    intent: Disconnect an app
    question: How do I disconnect an app from my account?
  - id: get_api_account_callouts
    intent: List closed notices
    question: Which notices have I closed?
  phrasing_ops: 10
  slug: pontofato-account-api
- baseURL: https://pontofato.com
  baseurl_source: declared
  description: The Acesso API from PontoFato — 1 operation(s) for acesso.
  name: PontoFato Acesso API
  phrasing_intents:
  - id: api_access
    intent: Discover the monthly data package
    question: What does the monthly data package include and how much does it cost?
  - id: api_access_buy
    intent: Buy 1000 basic data reads for $0.10
    question: How do I buy 1000 basic data reads for $0.10?
  phrasing_ops: 2
  slug: pontofato-acesso-api
- baseURL: https://pontofato.com
  baseurl_source: declared
  description: The Agent.json API from PontoFato — 1 operation(s) for agent.json.
  name: PontoFato Agent.json API
  phrasing_intents:
  - id: get_agent_json
    intent: Get the agent card
    question: What does the agent card contain?
  phrasing_ops: 1
  slug: pontofato-agent-json-api
- baseURL: https://pontofato.com
  baseurl_source: declared
  description: The Auth API from PontoFato — 8 operation(s) for auth.
  name: PontoFato Auth API
  phrasing_intents:
  - id: get_api_auth_bootstrap
    intent: Start the browser sign-in flow
    question: How does the browser get a CSRF token to sign in?
  - id: post_api_auth_logout
    intent: End the current session
    question: How do I revoke the session I'm signed in with?
  - id: post_api_auth_pwa_install
    intent: Install a personal app
    question: How do I install a personal app for my account?
  - id: post_api_auth_pwa_restore
    intent: Restore an installed app
    question: How do I restore an app I already installed?
  - id: get_api_auth_pwa_manifest
    intent: Read the app installation manifest
    question: Where is the private manifest for my installed app?
  - id: post_api_auth_wallet_agent_start
    intent: Start a wallet credential for an agent
    question: How does an agent without an account prove ownership of a wallet?
  - id: post_api_auth_wallet_agent_token
    intent: Get the wallet credential
    question: How do I turn the wallet signature into a credential?
  - id: post_api_auth_claim_wallets
    intent: Move wallet rights to the account
    question: What happens to what wallets did before I signed in?
  phrasing_ops: 8
  slug: pontofato-auth-api
- baseURL: https://pontofato.com
  baseurl_source: declared
  description: The Billing API from PontoFato — 1 operation(s) for billing.
  name: PontoFato Billing API
  phrasing_intents:
  - id: pricing
    intent: Discover billing and prepaid credit options
    question: What prepaid credit options are available for my account?
  phrasing_ops: 1
  slug: pontofato-billing-api
- baseURL: https://pontofato.com
  baseurl_source: declared
  description: The Consulta API from PontoFato — 7 operation(s) for consulta.
  name: PontoFato Consulta API
  phrasing_intents:
  - id: get_api_consulta_cadastro_by_cnpj
    intent: Get a company's basic registration record
    question: How do I get a company's name, status and address from its CNPJ?
  - id: get_api_consulta_endereco_by_cep
    intent: List addresses and companies for a CEP
    question: Which addresses and companies are located at a given CEP?
  - id: get_api_consulta_cep_by_cep
    intent: Look up an address by CEP
    question: What address matches a postal code?
  - id: get_api_consulta_sugerir
    intent: Suggest companies by name, CNPJ or contact
    question: Can I suggest companies by name, phone or email?
  - id: get_api_consulta
    intent: Check the free allowance and offers
    question: How many free company lookups do I have left today?
  - id: get_api_consulta_cnpj_by_cnpj
    intent: Look up a company with its CNIA and sanctions
    question: Can I require a CNIA check when looking up a company?
  - id: post_api_consulta_planos_by_oferta
    intent: Buy a plan or package
    question: How do I buy a plan with my credit or x402 wallet?
  phrasing_ops: 7
  slug: pontofato-consulta-api
- baseURL: https://pontofato.com
  baseurl_source: declared
  description: The Enderecos API from PontoFato — 1 operation(s) for enderecos.
  name: PontoFato Enderecos API
  phrasing_intents:
  - id: get_enderecos_uf_by_uf_cep_by_cep
    intent: Look up a CEP address record
    question: What is the address for a Brazilian postal code?
  phrasing_ops: 1
  slug: pontofato-enderecos-api
- baseURL: https://pontofato.com
  baseurl_source: declared
  description: The Erro Cliente API from PontoFato — 1 operation(s) for erro cliente.
  name: PontoFato Erro Cliente API
  phrasing_intents:
  - id: post_api_erro_cliente
    intent: Report a browser or app error
    question: How do I report a JavaScript error from the browser to the owner?
  phrasing_ops: 1
  slug: pontofato-erro-cliente-api
- baseURL: https://pontofato.com
  baseurl_source: declared
  description: The Funil API from PontoFato — 3 operation(s) for funil.
  name: PontoFato Funil API
  phrasing_intents:
  - id: post_api_funil
    intent: Report funnel steps from the browser
    question: How does the page report funnel events back to the funnel log?
  - id: get_api_funil_arquivos
    intent: List funnel log days
    question: Which days have funnel logs stored?
  - id: get_api_funil_arquivo
    intent: Read a funnel log part
    question: How do I read a part of the funnel log for one day?
  phrasing_ops: 3
  slug: pontofato-funil-api
- baseURL: https://pontofato.com
  baseurl_source: declared
  description: The Me API from PontoFato — 1 operation(s) for me.
  name: PontoFato Me API
  phrasing_intents:
  - id: get_api_me
    intent: Get the current global account
    question: Which global account is this product signed in as?
  phrasing_ops: 1
  slug: pontofato-me-api
- baseURL: https://pontofato.com
  baseurl_source: declared
  description: The Pagamento API from PontoFato — 1 operation(s) for pagamento.
  name: PontoFato Pagamento API
  phrasing_intents:
  - id: post_api_pagamento_aberto
    intent: Report a payment was shown
    question: How do I tell the payment system a charge was shown to the customer?
  phrasing_ops: 1
  slug: pontofato-pagamento-api
- baseURL: https://pontofato.com
  baseurl_source: declared
  description: The Partners API from PontoFato — 1 operation(s) for partners.
  name: PontoFato Partners API
  phrasing_intents:
  - id: get_api_partners
    intent: List ad packages and pending campaigns
    question: What ad packages are available for fixed-price placements?
  - id: post_api_partners
    intent: Submit and pay for an ad package
    question: How do I buy a fixed-price ad package?
  phrasing_ops: 2
  slug: pontofato-partners-api
- baseURL: https://pontofato.com
  baseurl_source: declared
  description: The Pontos API from PontoFato — 1 operation(s) for pontos.
  name: PontoFato Pontos API
  phrasing_intents:
  - id: get_api_pontos
    intent: Get addresses in a map area
    question: How do I get the addresses of every building in a city block?
  phrasing_ops: 1
  slug: pontofato-pontos-api
- baseURL: https://pontofato.com
  baseurl_source: declared
  description: The Pricing API from PontoFato — 1 operation(s) for pricing.
  name: PontoFato Pricing API
  phrasing_intents:
  - id: get_api_pricing
    intent: Get current prices and free allowances
    question: What is the current price of the API and how much is free?
  phrasing_ops: 1
  slug: pontofato-pricing-api
- baseURL: https://pontofato.com
  baseurl_source: declared
  description: The Realtime API from PontoFato — 1 operation(s) for realtime.
  name: PontoFato Realtime API
  phrasing_intents:
  - id: post_api_realtime_ticket
    intent: Get a short-lived ticket for a live screen
    question: How does a screen get access to a live channel?
  phrasing_ops: 1
  slug: pontofato-realtime-api
- baseURL: https://pontofato.com
  baseurl_source: declared
  description: The Relatorio API from PontoFato — 3 operation(s) for relatorio.
  name: PontoFato Relatorio API
  phrasing_intents:
  - id: get_api_relatorio_preco
    intent: Get the price of a location report
    question: How much does one-off commercial location report cost?
  - id: get_api_relatorio
    intent: Check if I already own a location report
    question: Do I already own a commercial location report for a postal code?
  - id: post_api_relatorio
    intent: Buy and generate a location report
    question: How do I buy a commercial location report for a postal code?
  - id: get_api_relatorio_by_cep
    intent: Check ownership of a location report by postal code
    question: Do I already own the location report for a given postal code?
  - id: post_api_relatorio_by_cep
    intent: Order a commercial location report by postal code
    question: Can I order a one-off report for a postal code?
  phrasing_ops: 5
  slug: pontofato-relatorio-api
- baseURL: https://pontofato.com
  baseurl_source: declared
  description: The Sugerir API from PontoFato — 1 operation(s) for sugerir.
  name: PontoFato Sugerir API
  phrasing_intents:
  - id: sugerir
    intent: Suggest places for a partial CEP or street
    question: Can I get CEP suggestions for a partial postal code?
  phrasing_ops: 1
  slug: pontofato-sugerir-api
- baseURL: https://pontofato.com
  baseurl_source: declared
  description: The Visit API from PontoFato — 1 operation(s) for visit.
  name: PontoFato Visit API
  phrasing_intents:
  - id: post_api_visit
    intent: Record a visit to a page
    question: How do I record a visit to a page from the browser?
  phrasing_ops: 1
  slug: pontofato-visit-api
- baseURL: https://pontofato.com
  baseurl_source: declared
  description: The Vitrine API from PontoFato — 4 operation(s) for vitrine.
  name: PontoFato Vitrine API
  phrasing_intents:
  - id: get_api_vitrine
    intent: Get the public product vitrine
    question: How many visitors and agents does the product have, according to the public vitrine?
  - id: get_api_vitrine_operador
    intent: Get the operator dashboard vitrine
    question: What does the operator dashboard see for the product?
  - id: get_api_vitrine_painel
    intent: Get the house dashboard vitrine
    question: What does the house dashboard show for the product?
  - id: get_api_vitrine_cursores
    intent: Get product cursor timestamps
    question: When did each product cursor last update?
  phrasing_ops: 4
  slug: pontofato-vitrine-api
- baseURL: https://pontofato.com
  baseurl_source: declared
  description: The X402 API from PontoFato — 1 operation(s) for x402.
  name: PontoFato X402 API
  phrasing_intents:
  - id: get_api_x402_cnpj_by_cnpj
    intent: Look up a CNPJ without an account
    question: Can I look up a company's Federal Revenue record without an account?
  phrasing_ops: 1
  slug: pontofato-x402-api
artifact_total: 73
common:
- group: design
  href: https://artifacts.apis.io/pontofato/lifecycle/pontofato-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/pontofato-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/pontofato/finops/pontofato-finops.yml
  title: ''
  type: FinOps
  url: finops/pontofato-finops.yml
- group: design
  href: https://artifacts.apis.io/pontofato/rules/pontofato-rules.yml
  title: ''
  type: Spectral
  url: rules/pontofato-rules.yml
- group: design
  href: https://artifacts.apis.io/pontofato/json-ld/pontofato-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pontofato-context.jsonld
- group: design
  href: https://artifacts.apis.io/pontofato/vocabulary/pontofato-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pontofato-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/pontofato/changelog/pontofato-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/pontofato-changelog.yml
- group: other
  href: https://artifacts.apis.io/pontofato/a2a/pontofato-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/pontofato-a2a.yml
- group: other
  href: https://artifacts.apis.io/pontofato/hosts/pontofato-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pontofato-hosts.yml
- group: build
  href: https://artifacts.apis.io/pontofato/integrations/pontofato-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/pontofato-integration-edges.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://pontofato.com/status
- group: docs
  title: ''
  type: APIReference
  url: https://pontofato.com/developers
- group: other
  href: https://artifacts.apis.io/pontofato/capabilities/pontofato-capability-edges.yml
  title: PontoFato Business Capability Map
  type: CapabilityMap
  url: capabilities/pontofato-capability-edges.yml
- group: agent
  title: ''
  type: MCPServer
  url: https://pontofato.com/mcp
- group: agent
  href: https://artifacts.apis.io/pontofato/agentic-access/pontofato-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pontofato-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/pontofato/security/pontofato-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/pontofato-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/pontofato/security/pontofato-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pontofato-domain-security.yml
- group: auth
  title: ''
  type: Security
  url: https://pontofato.com/.well-known/security.txt
- group: agent
  href: https://artifacts.apis.io/pontofato/mcp/pontofato-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/pontofato-mcp.yml
- group: build
  href: https://artifacts.apis.io/pontofato/mcp/pontofato-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/pontofato-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/pontofato/llms/pontofato-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pontofato-llms.txt
- group: agent
  href: https://artifacts.apis.io/pontofato/well-known/pontofato-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pontofato-well-known.yml
- group: auth
  href: https://artifacts.apis.io/pontofato/well-known/pontofato-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/pontofato-security.txt
- group: other
  href: https://artifacts.apis.io/pontofato/overlays/pontofato-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/pontofato-openapi-overlay.yaml
- group: design
  href: https://artifacts.apis.io/pontofato/conformance/pontofato-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pontofato-conformance.yml
- group: design
  href: https://artifacts.apis.io/pontofato/errors/pontofato-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pontofato-problem-types.yml
- group: auth
  href: https://artifacts.apis.io/pontofato/authentication/pontofato-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pontofato-authentication.yml
- group: design
  href: https://artifacts.apis.io/pontofato/conventions/pontofato-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pontofato-conventions.yml
- group: design
  href: https://artifacts.apis.io/pontofato/data-model/pontofato-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pontofato-data-model.yml
- group: commercial
  href: https://artifacts.apis.io/pontofato/plans/pontofato-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pontofato-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/pontofato/rate-limits/pontofato-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pontofato-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/pontofato/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: company
  title: ''
  type: Website
  url: https://pontofato.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://pontofato.com/#agentes
- group: commercial
  title: ''
  type: Pricing
  url: https://pontofato.com/#precos
- group: operate
  title: ''
  type: Support
  url: https://pontofato.com/#contato
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pontofato.com/termos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pontofato.com/privacidade
- group: commercial
  href: https://artifacts.apis.io/pontofato/terms/pontofato-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/pontofato-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/pontofato/privacy/pontofato-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pontofato-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/pontofato/eligibility/pontofato-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/pontofato-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/pontofato/ai-preferences/pontofato-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/pontofato-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/pontofato/data-license/pontofato-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/pontofato-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://pontofato.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://pontofato.com/.well-known/skills/index.json
created: '2026-09-05'
description: PontoFato provides a comprehensive Brazilian address and location intelligence platform that maps postal codes (CEP) and full addresses to official IBGE CNEFE census points, delivering precise latitude and longitude coordinates. It enriches data with Receita Federal business establishment information, enabling proximity and radius searches, full‑text street queries, and detailed company‑at‑location lookups. The service is agent‑first, offering a hosted MCP server and publishes its API catalog via llms.txt, supporting developers in building location‑aware applications across public and private sectors.
finops:
- has_sources: true
  method: derived
  name: PontoFato Finops
  primary_unit: ''
  service_category: ''
  slug: pontofato-finops
  template: true
image: https://pontofato.com/icon.svg
json_schemas:
- name: ApiAccess
  property_count: 9
  slug: pontofato-api-access
- name: Cep
  property_count: 6
  slug: pontofato-cep
- name: ConsultaCadastro
  property_count: 4
  slug: pontofato-consulta-cadastro
- name: ConsultaCnpj
  property_count: 27
  slug: pontofato-consulta-cnpj
- name: ConsultaCompra
  property_count: 10
  slug: pontofato-consulta-compra
- name: ConsultaEndereco
  property_count: 8
  slug: pontofato-consulta-endereco
- name: ConsultaServico
  property_count: 9
  slug: pontofato-consulta-servico
- name: Empresas
  property_count: 4
  slug: pontofato-empresas
- name: Local
  property_count: 4
  slug: pontofato-local
- name: Metricas
  property_count: 9
  slug: pontofato-metricas
- name: PaginaPonto
  property_count: 2
  slug: pontofato-pagina-ponto
- name: PaymentCredit
  property_count: 2
  slug: pontofato-payment-credit
- name: PaymentQuota
  property_count: 7
  slug: pontofato-payment-quota
- name: PaymentX402
  property_count: 16
  slug: pontofato-payment-x402
- name: PontosDaArea
  property_count: 4
  slug: pontofato-pontos-da-area
- name: Proximo
  property_count: 18
  slug: pontofato-proximo
- name: Raio
  property_count: 7
  slug: pontofato-raio
- name: RelatorioPonto
  property_count: 7
  slug: pontofato-relatorio-ponto
- name: RelatorioPreco
  property_count: 4
  slug: pontofato-relatorio-preco
- name: Saude
  property_count: 5
  slug: pontofato-saude
- name: SugestoesDeLugares
  property_count: 2
  slug: pontofato-sugestoes-de-lugares
- name: Unidades
  property_count: 8
  slug: pontofato-unidades
- name: Vizinhanca
  property_count: 13
  slug: pontofato-vizinhanca
jsonld:
- class_count: 85
  name: Pontofato Context
  property_count: 339
  slug: pontofato-context
layout: provider
mcp_servers:
- description: ''
  name: PontoFato MCP Server
  slug: mcp
modified: '2026-09-05'
name: PontoFato
nav: Providers
network: true
overview: 'PontoFato publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 36 APIs, including Apis.json API, Buscar API, Cep API, and 33 more. Tagged areas include Brazilian CEP, address geocoding, IBGE CNEFE, Geospatial, and latitude/longitude.


  The PontoFato catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  PontoFato''s developer surface includes changelog, API reference, authentication, getting-started guide, pricing, support, and 38 more developer resources.'
plans:
- name: PontoFato Plans Pricing
  plan_count: 3
  slug: pontofato-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 1
  name: PontoFato Rate Limits
  slug: pontofato-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: PontoFato API Rules
  rule_count: 57
  severity_counts:
    error: 42
    hint: 0
    info: 3
    warn: 12
  slug: pontofato-rules
score:
  band: strong
  composite: 57.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.81
      facet: regulatory
      mean: 13.3
      score: 32.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.71
  coverage:
    artifact_dirs: 42
    catalog_earned: 77.8
    catalog_earned_first_party: 20.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 69.2
    developer_ergonomics: 37.8
    discoverability: 73.3
    operational_transparency: 52.4
  previous_composite: 57.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 36
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/pontofato/pontofato-2026-10-11T112703.png
security:
- kind: authentication
  name: PontoFato Authentication
  slug: pontofato-authentication
  summary_line: none/http-bearer/x402-payment · 4 schemes
- kind: domain-security
  name: PontoFato Domain Security
  slug: pontofato-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: PontoFato Vulnerability Disclosure
  slug: pontofato-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: resolve-a-brazilian-cep-to-official-ibge-coordinates
  slug: pontofato-cep-to-coordinates
  url: https://artifacts.apis.io/pontofato/skills/pontofato-cep-to-coordinates.md
- name: find-companies-at-and-around-a-brazilian-location
  slug: pontofato-companies-at-location
  url: https://artifacts.apis.io/pontofato/skills/pontofato-companies-at-location.md
- name: getting-started
  slug: pontofato-getting_started-skill
  url: https://artifacts.apis.io/pontofato/skills/pontofato-getting_started-skill.md
- name: pay-for-pontofato-calls-with-x402-or-prepaid-credit
  slug: pontofato-pay-with-x402
  url: https://artifacts.apis.io/pontofato/skills/pontofato-pay-with-x402.md
slug: pontofato
tags:
- Brazilian CEP
- address geocoding
- IBGE CNEFE
- Geospatial
- latitude/longitude
- CNPJ
- Receita Federal
- Business Registry
- Location Intelligence
- proximity search
- radius search
- Open Government Data
- Agent-Native
- MCP
- x402 Micropayments
website: https://pontofato.com/
---
